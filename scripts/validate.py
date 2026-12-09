#!/usr/bin/env python3
"""Validate OPBPSPPCDD bridge vocabulary and canonical worked-example datasets.

Checks:
- bridge vocabulary, context, SHACL shapes, alignment profile, and examples parse
- required context mappings and bridge terms exist
- JSON-LD example round-trip is isomorphic
- Tier 1 alignment stays separate from concept examples (no OPB typing leakage)
- SHACL validates bridge/alignment/examples and worked-example datasets
- SPARQL checks verify key semantic distinctions
- named-graph boundaries and negative OPB leakage checks pass
- OWL RL consistency and unsatisfiable-class checks pass (see owl_checks.py)

Usage:
  python3 scripts/validate.py            # run all checks (bridge + examples + negative entailment)
  python3 scripts/validate.py --bridge   # bridge/core checks only
  python3 scripts/validate.py --examples # worked-example checks only
  python3 scripts/validate.py --negative # negative entailment / Tier 2 leakage checks only
  python3 scripts/validate.py --owl      # OWL consistency / unsatisfiable-class checks only
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from pyshacl import validate as shacl_validate
from rdflib import Dataset, Graph, Namespace, OWL, RDF, RDFS, URIRef
from rdflib.compare import isomorphic, to_isomorphic

import owl_checks

ROOT = Path(__file__).resolve().parents[1]
BRIDGE_TTL = ROOT / "rdf/opbpsppcdd-bridge.ttl"
BRIDGE_SHAPES = ROOT / "rdf/opbpsppcdd-bridge.shapes.ttl"
BRIDGE_CONTEXT = ROOT / "rdf/opbpsppcdd-bridge.context.jsonld"
ALIGNMENT_PROFILE = ROOT / "rdf/opbpsppcdd-bridge-alignment-profile.ttl"
CONCEPT_EXAMPLES = ROOT / "rdf/examples/concept-examples.jsonld"
ALIGNMENT_EXAMPLE = ROOT / "rdf/examples/opb-alignment-example.ttl"
WE_VOCAB = ROOT / "rdf/worked-example-vocab.ttl"
WE_SHAPES = ROOT / "rdf/worked-example-shapes.ttl"
EXAMPLE_DATASETS = [
    ROOT / "rdf/examples/engineering-system.trig",
    ROOT / "rdf/examples/agent-observability.trig",
    ROOT / "rdf/examples/medical-device.trig",
]
QUERIES = {
    "framework_inventory": ROOT / "rdf/queries/framework_inventory.rq",
    "engineering_envelope": ROOT / "rdf/queries/engineering_envelope.rq",
    "agent_observability": ROOT / "rdf/queries/agent_observability.rq",
    "medical_risk_trace": ROOT / "rdf/queries/medical_risk_trace.rq",
    "cross_example_bridge_terms": ROOT / "rdf/queries/cross_example_bridge_terms.rq",
}

BRIDGE = Namespace("https://wcgw.world/ns/bridge#")
WE = Namespace("https://wcgw.world/ns/worked-examples#")

# IRIs that denote OPB terms (real BioPortal pattern and the placeholder
# pattern used by this repository's examples). An OPB IRI must never appear
# as the class of a formal OWL/RDF class assertion in Tier 2 data.
OPB_IRI_PREFIXES = (
    "http://purl.obolibrary.org/obo/OPB_",
    "https://example.org/placeholder/opb/",
)

# Formal OWL/RDF class-assignment predicates whose object (or subject, for
# subClassOf) must not be an OPB class in Tier 2 correspondence data.
FORBIDDEN_CLASS_PREDICATES = (RDF.type, RDFS.subClassOf, OWL.equivalentClass)

# Directory holding small isolated adversarial fixtures for negative entailment
# and Tier 2 leakage regression testing (see issue #6).
NEGATIVE_TESTS_DIR = ROOT / "rdf/tests"

# Small fixtures for the OWL consistency / unsatisfiable-class checks (issue #5).
OWL_TESTS_DIR = ROOT / "rdf/tests/owl"

EXPECTED_EXAMPLE_TRIPLES = {
    (URIRef("https://example.org/concept/hazard-unintended-braking"), RDF.type, BRIDGE.ConceptNode),
    (URIRef("https://example.org/concept/hazard-unintended-braking"), BRIDGE.cddType, BRIDGE.HAZARD),
    (URIRef("https://example.org/concept/hazard-unintended-braking"), BRIDGE.psppDimension, BRIDGE.process),
    (URIRef("https://example.org/concept/hazard-unintended-braking"), BRIDGE.classifiedAs, URIRef("https://example.org/placeholder/opb/OPB_PLACEHOLDER_PROCESS_TERM")),
    (URIRef("https://example.org/concept/constraint-max-speed"), RDF.type, BRIDGE.ConceptNode),
    (URIRef("https://example.org/concept/constraint-max-speed"), BRIDGE.cddType, BRIDGE.CONSTRAINT),
    (URIRef("https://example.org/concept/constraint-max-speed"), BRIDGE.psppDimension, BRIDGE.property),
    (URIRef("https://example.org/concept/constraint-max-speed"), BRIDGE.classifiedAs, URIRef("https://example.org/placeholder/opb/OPB_PLACEHOLDER_PROPERTY_TERM")),
    (URIRef("https://example.org/concept/safety-function-braking-distance"), RDF.type, BRIDGE.ConceptNode),
    (URIRef("https://example.org/concept/safety-function-braking-distance"), BRIDGE.cddType, BRIDGE.SAFETY_FUNCTION),
    (URIRef("https://example.org/concept/safety-function-braking-distance"), BRIDGE.psppDimension, BRIDGE.performance),
    (URIRef("https://example.org/concept/safety-function-braking-distance"), BRIDGE.classifiedAs, URIRef("https://example.org/placeholder/opb/OPB_PLACEHOLDER_PERFORMANCE_TERM")),
    (URIRef("https://example.org/concept/safety-function-braking-distance"), BRIDGE.hasCorrespondence, URIRef("https://example.org/correspondence/safety-function-braking-distance-opb")),
    (URIRef("https://example.org/correspondence/safety-function-braking-distance-opb"), RDF.type, BRIDGE.Correspondence),
    (URIRef("https://example.org/correspondence/safety-function-braking-distance-opb"), BRIDGE.targetTerm, URIRef("https://example.org/placeholder/opb/OPB_PLACEHOLDER_PERFORMANCE_TERM")),
    (URIRef("https://example.org/correspondence/safety-function-braking-distance-opb"), BRIDGE.correspondenceRelation, BRIDGE.related),
    (URIRef("https://example.org/correspondence/safety-function-braking-distance-opb"), BRIDGE.groundingCoverage, BRIDGE.partial),
}


class ValidationFailure(Exception):
    pass


def fail(msg: str) -> None:
    raise ValidationFailure(msg)


def ok(msg: str) -> None:
    print(f"OK: {msg}")


def is_opb_iri(term) -> bool:
    """True when an RDF term is an OPB term IRI (real or placeholder pattern)."""
    return isinstance(term, URIRef) and any(
        str(term).startswith(prefix) for prefix in OPB_IRI_PREFIXES
    )


def find_opb_class_assertions(graph) -> list[tuple]:
    """Return triples in *graph* that assert a formal OWL/RDF class relationship
    to an OPB class.

    These are the Tier 2 leakage patterns that must be absent:
    - rdf:type  with an OPB class as object   (class membership)
    - rdfs:subClassOf with an OPB class as object or subject (subclassing)
    - owl:equivalentClass with an OPB class on either side (equivalence)

    Only the actual RDF terms/graph structure are inspected; no serialized
    text matching is used.
    """
    findings: list[tuple] = []
    for s, p, o in graph:
        if p == RDF.type:
            if is_opb_iri(o):
                findings.append((s, p, o))
        elif p == RDFS.subClassOf:
            if is_opb_iri(o):
                findings.append((s, p, o))
            if is_opb_iri(s):
                findings.append((s, p, o))
        elif p == OWL.equivalentClass:
            if is_opb_iri(o) or is_opb_iri(s):
                findings.append((s, p, o))
    return findings


def _graph_from_triples(triples) -> Graph:
    g = Graph()
    for t in triples:
        g.add(t)
    return g


def parse_graph(path: Path, fmt: str) -> Graph:
    g = Graph()
    try:
        g.parse(path.as_posix(), format=fmt)
    except Exception as e:  # noqa: BLE001
        fail(f"parse error ({path.relative_to(ROOT)}): {e}")
    return g


def parse_dataset(path: Path) -> Dataset:
    ds = Dataset()
    try:
        ds.parse(path.as_posix(), format="trig")
    except Exception as e:  # noqa: BLE001
        fail(f"parse error ({path.relative_to(ROOT)}): {e}")
    return ds


def shacl_or_fail(data_graph: Graph, shapes_graph: Graph, label: str) -> None:
    conforms, _, report = shacl_validate(
        data_graph=data_graph,
        shacl_graph=shapes_graph,
        inference="rdfs",
        abort_on_first=False,
        allow_infos=True,
        allow_warnings=True,
        advanced=True,
    )
    if not conforms:
        fail(f"{label} SHACL validation failed:\n{report}")
    ok(f"{label} SHACL conforms")


def check_files_exist(paths: list[Path]) -> None:
    for p in paths:
        if not p.exists():
            fail(f"missing file: {p.relative_to(ROOT)}")


def validate_bridge() -> tuple[Graph, Graph]:
    check_files_exist([BRIDGE_TTL, BRIDGE_SHAPES, BRIDGE_CONTEXT, ALIGNMENT_PROFILE, CONCEPT_EXAMPLES, ALIGNMENT_EXAMPLE])
    vocab = parse_graph(BRIDGE_TTL, "turtle")
    shapes = parse_graph(BRIDGE_SHAPES, "turtle")
    profile = parse_graph(ALIGNMENT_PROFILE, "turtle")
    examples = parse_graph(CONCEPT_EXAMPLES, "json-ld")
    alignment = parse_graph(ALIGNMENT_EXAMPLE, "turtle")
    ok(f"parsed bridge artifacts ({len(vocab)} vocab triples, {len(shapes)} shape triples, {len(examples)} example triples)")

    context = json.loads(BRIDGE_CONTEXT.read_text()).get("@context", {})
    required = {
        "ConceptNode": "bridge:ConceptNode",
        "Correspondence": "bridge:Correspondence",
        "AlignmentAssertion": "bridge:AlignmentAssertion",
        "cddType": "bridge:cddType",
        "psppDimension": "bridge:psppDimension",
        "classifiedAs": "bridge:classifiedAs",
        "hasCorrespondence": "bridge:hasCorrespondence",
        "targetTerm": "bridge:targetTerm",
        "correspondenceRelation": "bridge:correspondenceRelation",
        "groundingCoverage": "bridge:groundingCoverage",
        "subject": "bridge:subject",
        "assertionKind": "bridge:assertionKind",
        "justification": "bridge:justification",
        "reviewStatus": "bridge:reviewStatus",
        "sourceReference": "bridge:sourceReference",
        "process": "bridge:process",
        "structure": "bridge:structure",
        "property": "bridge:property",
        "performance": "bridge:performance",
        "exact": "bridge:exact",
        "related": "bridge:related",
        "partial": "bridge:partial",
        "HAZARD": "bridge:HAZARD",
        "CONSTRAINT": "bridge:CONSTRAINT",
        "SAFETY_FUNCTION": "bridge:SAFETY_FUNCTION",
    }
    for key, value in required.items():
        got = context.get(key)
        if isinstance(got, dict):
            got = got.get("@id")
        if got != value:
            fail(f"context mapping mismatch for {key}: {got!r} != {value!r}")
    if context.get("bridge") != str(BRIDGE):
        fail("context bridge prefix mismatch")
    ok("JSON-LD context mappings")

    example_nodes = {s for s, _, _ in EXPECTED_EXAMPLE_TRIPLES}
    actual = {
        (s, p, o)
        for s, p, o in examples
        if s in example_nodes
        and p in {RDF.type, BRIDGE.cddType, BRIDGE.psppDimension, BRIDGE.classifiedAs, BRIDGE.hasCorrespondence, BRIDGE.targetTerm, BRIDGE.correspondenceRelation, BRIDGE.groundingCoverage}
    }
    missing = EXPECTED_EXAMPLE_TRIPLES - actual
    extra = actual - EXPECTED_EXAMPLE_TRIPLES
    if missing or extra:
        fail(f"example graph mismatch (missing={len(missing)} extra={len(extra)})")
    ok("bridge concept/correspondence example graph")

    roundtrip = Graph()
    roundtrip.parse(data=examples.serialize(format="turtle"), format="turtle")
    if not isomorphic(to_isomorphic(examples), to_isomorphic(roundtrip)):
        fail("JSON-LD and Turtle round-trip graphs are not isomorphic")
    ok("JSON-LD/Turtle round-trip isomorphic")

    required_terms = [
        BRIDGE.ConceptNode, BRIDGE.PSPPDimension, BRIDGE.CDDConceptType, BRIDGE.Correspondence,
        BRIDGE.CorrespondenceRelation, BRIDGE.GroundingCoverage, BRIDGE.AlignmentAssertion,
        BRIDGE.cddType, BRIDGE.psppDimension, BRIDGE.classifiedAs, BRIDGE.hasCorrespondence,
        BRIDGE.targetTerm, BRIDGE.correspondenceRelation, BRIDGE.groundingCoverage, BRIDGE.subject,
        BRIDGE.assertionKind, BRIDGE.justification, BRIDGE.reviewStatus, BRIDGE.sourceReference,
        BRIDGE.process, BRIDGE.structure, BRIDGE.property, BRIDGE.performance,
        BRIDGE.HAZARD, BRIDGE.CONSTRAINT, BRIDGE.SAFETY_FUNCTION,
    ]
    for term in required_terms:
        if (term, None, None) not in vocab and (None, None, term) not in vocab:
            fail(f"vocabulary missing term: {term}")
    ok("bridge vocabulary terms present")

    for s, _, o in examples.triples((None, RDF.type, None)):
        if str(o).startswith("https://example.org/placeholder/opb/"):
            fail(f"concept example uses placeholder OPB IRI as rdf:type: {s} {o}")
    if not list(alignment.triples((URIRef("https://example.org/concept/safety-function-braking-distance"), RDF.type, URIRef("https://example.org/placeholder/opb/OPB_PLACEHOLDER_PERFORMANCE_CLASS")))):
        fail("alignment example missing formal rdf:type assertion")
    if not list(alignment.triples((None, RDF.type, BRIDGE.AlignmentAssertion))):
        fail("alignment example missing AlignmentAssertion record")
    if not list(alignment.triples((None, BRIDGE.justification, None))):
        fail("alignment example missing justification")
    ok("Tier 1 alignment example is separate and justified")

    shacl_or_fail(examples + vocab, shapes, "bridge concept examples")
    shacl_or_fail(alignment + vocab, shapes, "bridge alignment example")

    imports = [str(o) for _, _, o in profile.triples((URIRef("https://wcgw.world/ns/bridge/alignment-profile"), URIRef("http://www.w3.org/2002/07/owl#imports"), None))]
    if any("bhi.washington.edu/OPB" in i for i in imports):
        fail("alignment profile imports OPB directly (not allowed in-repo)")
    if str(BRIDGE).rstrip("#") not in [i.rstrip("#") for i in imports]:
        fail("alignment profile must import bridge vocabulary")
    ok("alignment profile imports bridge only")

    return vocab, shapes


def validate_worked_examples(vocab: Graph, bridge_shapes: Graph) -> tuple[Dataset, Graph]:
    check_files_exist([WE_VOCAB, WE_SHAPES, *EXAMPLE_DATASETS, *QUERIES.values()])
    we_vocab = parse_graph(WE_VOCAB, "turtle")
    we_shapes = parse_graph(WE_SHAPES, "turtle")
    merged = Dataset()
    for ex in EXAMPLE_DATASETS:
        ds = parse_dataset(ex)
        for ctx in ds.graphs():
            for t in ctx:
                merged.graph(ctx.identifier).add(t)
        ok(f"parsed {ex.relative_to(ROOT)} ({len(ds)} quads)")

    data_graph = Graph()
    for g in (vocab, we_vocab):
        for t in g:
            data_graph.add(t)
    for ctx in merged.graphs():
        for t in ctx:
            data_graph.add(t)

    shacl_or_fail(data_graph, bridge_shapes, "worked examples (bridge shapes)")
    shacl_or_fail(data_graph, we_shapes, "worked examples (example shapes)")

    rows = list(merged.query(QUERIES["framework_inventory"].read_text()))
    if len(rows) < 20:
        fail(f"framework_inventory returned too few rows: {len(rows)}")
    ok(f"framework_inventory rows={len(rows)}")

    eng_rows = list(merged.query(QUERIES["engineering_envelope"].read_text()))
    if len(eng_rows) != 1:
        fail(f"engineering_envelope expected 1 row, got {len(eng_rows)}")
    r = eng_rows[0]
    if str(r.envelope) != "https://wcgw.world/examples/engineering-system#OperatingEnvelope":
        fail(f"engineering_envelope bound wrong envelope: {r.envelope}")
    if str(r.function) != "https://wcgw.world/examples/engineering-system#SpeedLimitingFunction":
        fail(f"engineering_envelope bound wrong function: {r.function}")
    if str(r.req) != "https://wcgw.world/examples/engineering-system#SpeedLimitingRequirement":
        fail(f"engineering_envelope bound wrong requirement: {r.req}")
    ok("engineering_envelope row semantically bound")

    rows = list(merged.query(QUERIES["agent_observability"].read_text()))
    statuses = {str(r.status) for r in rows}
    if not {"design-variable", "not_observed", "hypothesized"}.issubset(statuses):
        fail(f"agent_observability missing statuses: {statuses}")
    ok(f"agent_observability statuses={sorted(statuses)}")

    rows = list(merged.query(QUERIES["medical_risk_trace"].read_text()))
    phases = {str(r.phase) for r in rows if r.phase}
    if len(rows) < 4 or not {"initial", "residual"}.issubset(phases):
        fail(f"medical_risk_trace missing rows/phases: rows={len(rows)} phases={sorted(phases)}")
    ok(f"medical_risk_trace rows={len(rows)} phases={sorted(phases)}")

    rows = list(merged.query(QUERIES["cross_example_bridge_terms"].read_text()))
    graphs = {str(r.g) for r in rows}
    expected_graphs = {
        "https://wcgw.world/examples/engineering-system#model",
        "https://wcgw.world/examples/agent-observability#model",
        "https://wcgw.world/examples/medical-device#model",
    }
    if not expected_graphs.issubset(graphs):
        fail(f"cross_example_bridge_terms missing graphs: {expected_graphs - graphs}")
    ok("cross-example bridge-term query covers all examples")

    def g(name: str):
        return merged.graph(URIRef(name))

    for ex, meta in [
        ("engineering-system", "https://wcgw.world/examples/engineering-system#metadata"),
        ("agent-observability", "https://wcgw.world/examples/agent-observability#metadata"),
        ("medical-device", "https://wcgw.world/examples/medical-device#metadata"),
    ]:
        if any(g(meta).subjects(RDF.type, BRIDGE.ConceptNode)):
            fail(f"{ex} metadata graph contains ConceptNode")
    for ex, corr in [
        ("engineering-system", "https://wcgw.world/examples/engineering-system#correspondences"),
        ("agent-observability", "https://wcgw.world/examples/agent-observability#correspondences"),
        ("medical-device", "https://wcgw.world/examples/medical-device#correspondences"),
    ]:
        if not any(g(corr).subjects(RDF.type, BRIDGE.Correspondence)):
            fail(f"{ex} correspondences graph missing Correspondence records")
        if any(g(corr).subjects(RDF.type, BRIDGE.ConceptNode)):
            fail(f"{ex} correspondences graph contains ConceptNode")
    ok("named-graph boundaries hold")

    for _, _, o in data_graph.triples((None, RDF.type, None)):
        if str(o).startswith("http://purl.obolibrary.org/obo/OPB_"):
            fail(f"found forbidden OPB rdf:type assertion: {o}")
    if any(merged.subjects(RDF.type, BRIDGE.AlignmentAssertion)):
        fail("worked examples must not contain Tier 1 AlignmentAssertion instances")
    bad = list(merged.query(
        """
        PREFIX bridge: <https://wcgw.world/ns/bridge#>
        SELECT ?node ?opb WHERE {
          GRAPH ?g { ?node a bridge:ConceptNode ; bridge:hasCorrespondence ?c . ?c bridge:targetTerm ?opb . }
          FILTER(STRSTARTS(STR(?opb),"http://purl.obolibrary.org/obo/OPB_"))
          ?node a ?opb .
        }
        """
    ))
    if bad:
        fail(f"correspondence leaked into rdf:type assertion: {bad[0]}")
    ok("no OPB typing/Tier 1 leakage in worked examples")

    return merged, data_graph


def validate_negative_entailment(
    vocab: Graph | None = None,
    merged: Dataset | None = None,
    data_graph: Graph | None = None,
) -> None:
    """Negative entailment and Tier 2 leakage checks (issue #6).

    Central invariant: a Tier 2 correspondence between a WCGW/bridge concept
    and an OPB term does not, by itself, establish OWL class membership,
    subclassing, equivalence, or any other formal ontological assertion.

    The checks cover:
    A. Direct graph assertions  - Tier 2 data contains no forbidden OPB
       rdf:type / rdfs:subClassOf / owl:equivalentClass assertions.
    B. Entailment leakage       - an OWL RL closure over Tier 2 data (the Tier
       1 alignment graph is deliberately excluded) infers no OPB class
       assertions. Asserted vs inferred triples are reported separately.
    C. Adversarial fixtures     - isolated valid Tier 2 fixtures must pass,
       while deliberately malformed leakage fixtures must be detected.
    D. Tier 1 preservation      - explicit justified AlignmentAssertion
       typing remains permitted in its designated artifact.

    Named-graph boundaries are respected: correspondence data living in a
    correspondence graph is never interpreted as an assertion in the model
    graph, and each named graph is checked independently.
    """
    # --- Reuse already-parsed artifacts where available, parse the rest ---
    if vocab is None:
        vocab = parse_graph(BRIDGE_TTL, "turtle")
    examples = parse_graph(CONCEPT_EXAMPLES, "json-ld")
    alignment = parse_graph(ALIGNMENT_EXAMPLE, "turtle")
    if merged is None:
        merged = Dataset()
        for ex in EXAMPLE_DATASETS:
            ds = parse_dataset(ex)
            for ctx in ds.graphs():
                for t in ctx:
                    merged.graph(ctx.identifier).add(t)
    if data_graph is None:
        data_graph = Graph()
        for g in (vocab,):
            for t in g:
                data_graph.add(t)
        for ctx in merged.graphs():
            for t in ctx:
                data_graph.add(t)

    # --- A. Direct graph assertions: Tier 2 data has no OPB class assertions ---
    findings = find_opb_class_assertions(examples)
    if findings:
        fail(f"direct OPB class assertion in Tier 2 concept examples: {findings}")
    ok("no direct OPB class assertions in Tier 2 concept examples")

    for ctx in merged.graphs():
        graph_findings = find_opb_class_assertions(merged.graph(ctx.identifier))
        if graph_findings:
            fail(
                f"direct OPB class assertion in worked-example graph {ctx.identifier}: "
                f"{graph_findings}"
            )
    ok("no direct OPB class assertions in worked-example named graphs (graph boundaries respected)")

    findings = find_opb_class_assertions(data_graph)
    if findings:
        fail(f"direct OPB class assertion in flat worked-example data: {findings}")
    ok("no direct OPB class assertions in flat worked-example data")

    # --- B. Entailment leakage: OWL RL over Tier 2 data only (Tier 1 excluded) ---
    try:
        from owlrl import DeductiveClosure, OWLRL_Semantics
    except ImportError:  # pragma: no cover - owlrl is a repo dependency
        fail("owlrl is not installed; cannot run OWL RL entailment leakage check")
        return

    # Build the entailment input from bridge vocabulary + Tier 2 data. The Tier 1
    # alignment example is deliberately NOT included: it contains an explicit,
    # justified OPB rdf:type assertion, and including it would trivially produce
    # an OPB class assertion that is asserted, not inferred from correspondence.
    entail_graph = Graph()
    for t in vocab:
        entail_graph.add(t)
    for t in examples:
        entail_graph.add(t)
    for ctx in merged.graphs():
        for t in ctx:
            entail_graph.add(t)

    asserted = set(entail_graph)
    asserted_count = len(asserted)
    DeductiveClosure(OWLRL_Semantics).expand(entail_graph)
    inferred_triples = set(entail_graph) - asserted
    inferred_findings = find_opb_class_assertions(_graph_from_triples(inferred_triples))

    if inferred_findings:
        fail(
            f"OWL RL entailment leaked OPB class assertions from Tier 2 correspondence data: "
            f"{inferred_findings}"
        )
    ok(
        f"no OWL RL inferred OPB class assertions (entailment leakage absent; "
        f"asserted={asserted_count}, inferred={len(inferred_triples)})"
    )

    # --- C. Adversarial fixtures ---
    should_pass = [
        "t2-classified-as-only.ttl",
        "t2-correspondence-record.ttl",
        "t2-correspondence-metadata.ttl",
    ]
    should_detect = [
        "leak-rdf-type.ttl",
        "leak-equivalent-class.ttl",
        "leak-subclass-of.ttl",
    ]

    for name in should_pass:
        path = NEGATIVE_TESTS_DIR / name
        if not path.exists():
            fail(f"missing Tier 2 fixture: {path.relative_to(ROOT)}")
            continue
        fixture = parse_graph(path, "turtle")
        findings = find_opb_class_assertions(fixture)
        if findings:
            fail(f"valid Tier 2 fixture {name} flagged as leakage: {findings}")
        ok(f"valid Tier 2 fixture {name}: no leakage detected")

    for name in should_detect:
        path = NEGATIVE_TESTS_DIR / name
        if not path.exists():
            fail(f"missing leakage fixture: {path.relative_to(ROOT)}")
            continue
        fixture = parse_graph(path, "turtle")
        findings = find_opb_class_assertions(fixture)
        if not findings:
            fail(
                f"malformed leakage fixture {name} was NOT detected "
                f"(expected a forbidden OPB class assertion)"
            )
        ok(f"malformed leakage fixture {name}: leakage detected ({len(findings)} assertion(s))")

    # --- D. Tier 1 preservation: explicit justified alignment assertions remain permitted ---
    tier1_typing = [
        (s, p, o)
        for s, p, o in alignment.triples((None, RDF.type, None))
        if is_opb_iri(o)
    ]
    if not tier1_typing:
        fail("alignment example missing explicit OPB rdf:type assertion (Tier 1)")
    if not list(alignment.triples((None, RDF.type, BRIDGE.AlignmentAssertion))):
        fail("alignment example missing AlignmentAssertion record")
    if not list(alignment.triples((None, BRIDGE.justification, None))):
        fail("alignment example missing justification")
    ok(
        f"Tier 1 explicit justified alignment assertions remain permitted "
        f"({len(tier1_typing)} OPB rdf:type assertion(s) in alignment graph)"
    )


def validate_owl(vocab: Graph | None = None, merged: Dataset | None = None) -> None:
    """OWL consistency and unsatisfiable-class checks (issue #5).

    A. Vocabularies (bridge, worked-example vocab, alignment profile) are
       consistent and declare no unsatisfiable named class.
    B. Data checked against its vocabularies is consistent: Tier 2 concept
       examples, the Tier 1 alignment example, and the worked-example datasets.
       OWL reasoning runs over the union of a dataset's named graphs on
       purpose: an inconsistency anywhere in the knowledge base matters,
       whatever graph it is recorded in (graph boundaries are SHACL's job).
    C. Fixtures in rdf/tests/owl: the valid fixture passes and every malformed
       fixture is detected, so a reasoner that silently stops working fails.

    Tool choice and limits (OWL 2 RL via owlrl) are documented in owl_checks.py.
    """
    if vocab is None:
        vocab = parse_graph(BRIDGE_TTL, "turtle")
    we_vocab = parse_graph(WE_VOCAB, "turtle")
    profile = parse_graph(ALIGNMENT_PROFILE, "turtle")
    if merged is None:
        merged = Dataset()
        for ex in EXAMPLE_DATASETS:
            ds = parse_dataset(ex)
            for ctx in ds.graphs():
                for t in ctx:
                    merged.graph(ctx.identifier).add(t)

    def no_problems(problems, what: str) -> None:
        problems = [p for p in problems if p is not None]
        if problems:
            fail("\n".join(p.describe() for p in problems))
        ok(what)

    # --- A. Vocabularies ---
    bridge_tbox = owl_checks.copy_graph(vocab)
    all_tbox = owl_checks.copy_graph(vocab, we_vocab)
    no_problems(
        [
            owl_checks.check_consistency(bridge_tbox, "bridge vocabulary"),
            owl_checks.check_consistency(all_tbox, "bridge + worked-example vocabulary"),
            owl_checks.check_consistency(
                owl_checks.copy_graph(vocab, profile), "bridge + alignment profile"
            ),
        ],
        "OWL RL consistency of bridge, worked-example vocabulary and alignment profile",
    )
    no_problems(
        owl_checks.check_unsatisfiable(all_tbox, "bridge + worked-example vocabulary"),
        f"no unsatisfiable classes ({len(owl_checks.declared_classes(all_tbox))} declared classes probed)",
    )

    # --- B. Data against its vocabularies ---
    examples = parse_graph(CONCEPT_EXAMPLES, "json-ld")
    alignment = parse_graph(ALIGNMENT_EXAMPLE, "turtle")
    no_problems(
        [
            owl_checks.check_consistency(
                owl_checks.copy_graph(vocab, examples), "Tier 2 concept examples"
            ),
            owl_checks.check_consistency(
                owl_checks.copy_graph(vocab, alignment), "Tier 1 alignment example"
            ),
            owl_checks.check_consistency(
                owl_checks.copy_graph(vocab, we_vocab, *merged.graphs()),
                "worked-example datasets (union of named graphs)",
            ),
        ],
        "OWL RL consistency of concept, alignment and worked-example data",
    )

    # --- C. Fixtures: (file, expected problem) ---
    fixtures = [
        ("owl-consistent.ttl", None),
        ("owl-inconsistent-disjoint.ttl", "inconsistent"),
        ("owl-inconsistent-pspp.ttl", "inconsistent"),
        ("owl-unsatisfiable-class.ttl", "unsatisfiable"),
    ]
    for name, expected in fixtures:
        path = OWL_TESTS_DIR / name
        if not path.exists():
            fail(f"missing OWL fixture: {path.relative_to(ROOT)}")
        graph = owl_checks.copy_graph(vocab, parse_graph(path, "turtle"))
        inconsistency = owl_checks.check_consistency(graph, name)
        unsat = [] if inconsistency else owl_checks.check_unsatisfiable(graph, name)
        found = "inconsistent" if inconsistency else ("unsatisfiable" if unsat else None)
        if found != expected:
            detail = inconsistency.describe() if inconsistency else "\n".join(
                p.describe() for p in unsat
            )
            fail(
                f"OWL fixture {name}: expected {expected or 'no problem'}, "
                f"got {found or 'no problem'}\n{detail}".rstrip()
            )
        problems = [inconsistency] if inconsistency else unsat
        if any(not p.responsible for p in problems):
            fail(f"OWL fixture {name}: problem found but no responsible axiom reported")
        ok(f"OWL fixture {name}: {found or 'no problem'} as expected")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate OPBPSPPCDD RDF/SHACL artifacts.")
    parser.add_argument("--bridge", action="store_true", help="run bridge/core checks only")
    parser.add_argument("--examples", action="store_true", help="run worked-example checks only")
    parser.add_argument(
        "--negative",
        action="store_true",
        help="run negative entailment/Tier 2 leakage checks only",
    )
    parser.add_argument(
        "--owl",
        action="store_true",
        help="run OWL consistency/unsatisfiable-class checks only",
    )
    args = parser.parse_args()
    if args.owl and not (args.bridge or args.examples or args.negative):
        try:
            validate_owl()
        except ValidationFailure as e:
            print(f"FAIL: {e}", file=sys.stderr)
            return 1
        print("PASS: validation complete")
        return 0
    run_bridge = args.bridge or not args.examples
    run_examples = args.examples or not args.bridge
    run_negative = args.negative or run_examples
    run_owl = args.owl or not (args.bridge or args.examples or args.negative)

    try:
        vocab, shapes = (None, None)
        merged, data_graph = (None, None)
        if run_bridge:
            vocab, shapes = validate_bridge()
        if run_examples:
            if vocab is None or shapes is None:
                vocab = parse_graph(BRIDGE_TTL, "turtle")
                shapes = parse_graph(BRIDGE_SHAPES, "turtle")
            merged, data_graph = validate_worked_examples(vocab, shapes)
        if run_negative:
            validate_negative_entailment(vocab, merged, data_graph)
        if run_owl:
            validate_owl(vocab, merged)
    except ValidationFailure as e:
        print(f"FAIL: {e}", file=sys.stderr)
        return 1
    except Exception as e:  # noqa: BLE001
        print(f"FAIL: unexpected error: {e}", file=sys.stderr)
        return 1

    print("PASS: validation complete")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
