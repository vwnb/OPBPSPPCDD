"""OWL consistency and unsatisfiable-class checks (issue #5).

Tool choice
-----------
The checks use the ``owlrl`` OWL 2 RL forward-chaining reasoner, which is
pure Python and already a dependency of ``scripts/validate.py`` (no Java, no
network, runs anywhere the rest of validation runs).

OWL 2 RL is *sound but incomplete* for OWL 2 DL: every problem it reports is
real, but some inconsistencies that need full DL reasoning (for example
reasoning by cases over ``owl:unionOf`` or existential chains) are not found.
A full DL reasoner such as HermiT (via ``owlready2``, needs Java) would be
complete; it can be added later if the vocabularies grow beyond what OWL RL
covers. The bridge vocabulary currently uses only RL-friendly constructs
(``rdfs:subClassOf``, domains/ranges, ``owl:FunctionalProperty``,
``owl:oneOf`` and ``owl:AllDifferent``).

How the checks work
-------------------
* **Consistency**: compute the OWL RL closure of a copy of the graph and
  collect the inconsistency messages ``owlrl`` records.
* **Unsatisfiable classes**: add one fresh "probe" individual per declared
  named class and look for inconsistencies that mention a probe. A class is
  unsatisfiable when its probe alone makes the vocabulary inconsistent. Every
  hit from the combined run is confirmed with that class's probe in
  isolation, so probes cannot interfere with each other.
* **Actionable reports**: when a check fails, the candidate axioms (schema
  axioms, plus data triples that mention a term named in the reasoner's
  messages) are shrunk to a minimal set that still causes the problem, and
  that set is reported next to the reasoner's own messages. If the graph has
  several independent causes, one of them is reported; fix it and re-run.

The input graphs are never modified.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Iterable

from owlrl import DeductiveClosure, OWLRL_Semantics
from rdflib import BNode, Graph, Literal, Namespace, OWL, RDF, RDFS, URIRef
from rdflib.collection import Collection

# Vocabulary owlrl uses to record inconsistency messages in the closure.
OWLRL_ERR = Namespace("http://www.daml.org/2002/03/agents/agent-ont#")

# Probe individuals use fixed-width ids so that one probe IRI is never a
# prefix of another when matched inside reasoner messages.
PROBE_PREFIX = "urn:opbpsppcdd:owl-probe:"

# Above this many candidate axioms, explanation is skipped (it re-runs the
# reasoner many times).
MAX_EXPLAIN_CANDIDATES = 2000

_ANNOTATION_PREDICATES = {
    RDFS.label, RDFS.comment, RDFS.seeAlso, RDFS.isDefinedBy,
    OWL.versionInfo, OWL.versionIRI, OWL.imports, OWL.priorVersion,
    OWL.backwardCompatibleWith, OWL.incompatibleWith, OWL.deprecated,
}
_LIST_PREDICATES = {RDF.first, RDF.rest}


@dataclass
class OwlProblem:
    """One failed OWL check, ready to print."""

    label: str
    messages: list[str]
    responsible: list[tuple] = field(default_factory=list)
    graph: Graph | None = None

    def describe(self) -> str:
        lines = [f"{self.label}:"]
        lines += [f"  reasoner: {m}" for m in self.messages]
        if self.responsible:
            lines.append("  caused by these axioms together (removing any one resolves it):")
            lines += [f"    {render_triple(self.graph, t)}" for t in self.responsible]
        elif self.graph is not None:
            lines.append("  (could not narrow it down to specific axioms)")
        return "\n".join(lines)


def copy_graph(*graphs: Iterable[tuple]) -> Graph:
    """Return a new graph holding the union of *graphs* (prefixes kept)."""
    g = Graph()
    for src in graphs:
        if isinstance(src, Graph):
            for prefix, ns in src.namespaces():
                g.bind(prefix, ns, override=False)
        for t in src:
            g.add(t)
    return g


def reasoner_errors(graph: Graph) -> list[str]:
    """Inconsistency messages from the OWL RL closure of *graph* (not modified)."""
    work = copy_graph(graph)
    DeductiveClosure(OWLRL_Semantics).expand(work)
    messages = {
        str(msg)
        for node in work.subjects(RDF.type, OWLRL_ERR.ErrorMessage)
        for msg in work.objects(node, OWLRL_ERR.error)
    }
    return sorted(messages)


def declared_classes(graph: Graph) -> list[URIRef]:
    """Named classes declared in *graph* (built-in OWL/RDF(S) classes excluded)."""
    builtin = (str(OWL), str(RDF), str(RDFS))
    classes = {
        c
        for kind in (OWL.Class, RDFS.Class)
        for c in graph.subjects(RDF.type, kind)
        if isinstance(c, URIRef) and not str(c).startswith(builtin)
    }
    return sorted(classes)


def _probe(i: int) -> URIRef:
    return URIRef(f"{PROBE_PREFIX}{i:06d}")


def _probe_errors(tbox: Graph, cls: URIRef) -> list[str]:
    probe = _probe(0)
    g = copy_graph(tbox)
    g.add((probe, RDF.type, cls))
    return [m for m in reasoner_errors(g) if str(probe) in m]


def find_unsatisfiable_classes(
    tbox: Graph, classes: Iterable[URIRef] | None = None
) -> dict[URIRef, list[str]]:
    """Map each unsatisfiable class in *tbox* to the reasoner messages showing it.

    *tbox* should itself be consistent (check that first); otherwise every
    class looks unsatisfiable.
    """
    classes = list(declared_classes(tbox) if classes is None else classes)
    if not classes:
        return {}
    probed = copy_graph(tbox)
    probes = {}
    for i, cls in enumerate(classes):
        probes[str(_probe(i))] = cls
        probed.add((_probe(i), RDF.type, cls))

    suspects = {
        cls
        for msg in reasoner_errors(probed)
        for probe, cls in probes.items()
        if probe in msg
    }
    confirmed = {}
    for cls in sorted(suspects):
        msgs = _probe_errors(tbox, cls)
        if msgs:
            confirmed[cls] = msgs
    return confirmed


def _is_candidate(t: tuple, mentioned: set[str]) -> bool:
    s, p, o = t
    if p in _ANNOTATION_PREDICATES or p in _LIST_PREDICATES:
        return False
    if isinstance(o, Literal) and p != RDF.type and not str(p).startswith(
        (str(OWL), str(RDFS))
    ):
        # Literal-valued data triples matter only when they are named.
        return str(s) in mentioned
    if str(p).startswith((str(OWL), str(RDFS))):
        return True
    if p == RDF.type and isinstance(o, URIRef) and str(o).startswith(str(OWL)):
        return True
    return str(s) in mentioned or str(o) in mentioned


def _mentioned_terms(graph: Graph, messages: list[str]) -> set[str]:
    terms = {str(x) for t in graph for x in t if isinstance(x, URIRef)}
    return {term for term in terms if any(term in m for m in messages)}


def explain(
    graph: Graph, still_failing: Callable[[Graph], bool], messages: list[str]
) -> list[tuple]:
    """A minimal set of candidate axioms in *graph* that together cause the failure.

    Candidate axioms that are not needed for *still_failing* are dropped in
    shrinking chunks (delta debugging); the final pass tries each remaining
    axiom alone. OWL RL inconsistency is monotonic, so every axiom returned is
    needed: removing any one of them from the reduced graph resolves the
    failure. If the graph has several independent causes, one is reported.
    """
    mentioned = _mentioned_terms(graph, messages)
    keep = sorted(
        (t for t in graph if _is_candidate(t, mentioned)),
        key=lambda x: tuple(str(v) for v in x),
    )
    if len(keep) > MAX_EXPLAIN_CANDIDATES:
        return []
    current = copy_graph(graph)
    chunk = max(1, len(keep) // 2)
    while True:
        i = 0
        while i < len(keep):
            part = keep[i : i + chunk]
            trial = copy_graph(current)
            for t in part:
                trial.remove(t)
            if still_failing(trial):
                current = trial
                del keep[i : i + chunk]
            else:
                i += chunk
        if chunk == 1:
            return keep
        chunk = max(1, chunk // 2)


def check_consistency(graph: Graph, label: str) -> OwlProblem | None:
    """None when *graph* is OWL RL consistent, otherwise an explained problem."""
    messages = reasoner_errors(graph)
    if not messages:
        return None
    responsible = explain(graph, lambda g: bool(reasoner_errors(g)), messages)
    return OwlProblem(f"{label} is inconsistent", messages, responsible, graph)


def check_unsatisfiable(tbox: Graph, label: str) -> list[OwlProblem]:
    """One explained problem per unsatisfiable declared class in *tbox*."""
    problems = []
    for cls, messages in find_unsatisfiable_classes(tbox).items():
        responsible = explain(
            tbox, lambda g, c=cls: bool(_probe_errors(g, c)), messages
        )
        name = tbox.namespace_manager.normalizeUri(cls)
        problems.append(
            OwlProblem(
                f"{label}: class {name} is unsatisfiable (no individual can belong to it)",
                [m.replace(str(_probe(0)), f"<an individual of {name}>") for m in messages],
                responsible,
                tbox,
            )
        )
    return problems


def render_term(graph: Graph | None, term) -> str:
    if graph is not None and isinstance(term, BNode):
        if (term, RDF.first, None) in graph:
            items = [render_term(graph, x) for x in Collection(graph, term)]
            return "( " + " ".join(items) + " )"
        return "[]"
    if graph is not None and isinstance(term, URIRef):
        try:
            return graph.namespace_manager.normalizeUri(term)
        except Exception:  # noqa: BLE001
            return f"<{term}>"
    return term.n3() if hasattr(term, "n3") else str(term)


def render_triple(graph: Graph | None, t: tuple) -> str:
    return " ".join(render_term(graph, x) for x in t) + " ."
