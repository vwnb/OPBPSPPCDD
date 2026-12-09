#!/usr/bin/env python3
"""Validate Phase 3 bridge artifacts.

Checks:
- Bridge vocabulary, SHACL shapes, alignment profile, and examples parse.
- JSON-LD context maps required terms to the expected IRIs.
- Concept example graph contains expected bridge annotations and correspondence.
- JSON-LD examples round-trip through Turtle as an isomorphic graph.
- Tier 1 formal alignment example is present in a separate file and is not an
  OPB typing assertion inside the concept examples.
- SHACL shapes validate the example graphs.

Exits nonzero on failure.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from pyshacl import validate
from rdflib import Graph, Namespace, RDF, URIRef
from rdflib.compare import isomorphic, to_isomorphic

ROOT = Path(__file__).resolve().parents[1]
TTL = ROOT / "rdf" / "opbpsppcdd-bridge.ttl"
CONTEXT = ROOT / "rdf" / "opbpsppcdd-bridge.context.jsonld"
EXAMPLES = ROOT / "rdf" / "examples" / "concept-examples.jsonld"
ALIGNMENT_EXAMPLE = ROOT / "rdf" / "examples" / "opb-alignment-example.ttl"
SHAPES = ROOT / "rdf" / "opbpsppcdd-bridge.shapes.ttl"
ALIGNMENT_PROFILE = ROOT / "rdf" / "opbpsppcdd-bridge-alignment-profile.ttl"

BRIDGE = Namespace("https://wcgw.world/ns/bridge#")

# Version IRI for the bridge vocabulary.
# This is the owl:versionIRI value used in ontology declarations.
BRIDGE_VERSION = "https://wcgw.world/ns/bridge/1.0.0/"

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


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def parse_graph(path: Path, fmt: str) -> Graph:
    g = Graph()
    try:
        g.parse(path, format=fmt)
    except Exception as e:  # noqa: BLE001
        fail(f"parse error ({path}): {e}")
    return g


def main() -> None:
    for path in (TTL, CONTEXT, EXAMPLES, ALIGNMENT_EXAMPLE, SHAPES, ALIGNMENT_PROFILE):
        if not path.exists():
            fail(f"missing file: {path}")

    vocab = parse_graph(TTL, "turtle")
    print(f"ok: parsed bridge vocabulary ({len(vocab)} triples)")
    shapes = parse_graph(SHAPES, "turtle")
    print(f"ok: parsed SHACL shapes ({len(shapes)} triples)")
    profile = parse_graph(ALIGNMENT_PROFILE, "turtle")
    print(f"ok: parsed alignment profile ({len(profile)} triples)")

    try:
        context = json.loads(CONTEXT.read_text())
    except Exception as e:  # noqa: BLE001
        fail(f"JSON-LD context parse error: {e}")
    ctx = context.get("@context", {})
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
        got = ctx.get(key)
        if isinstance(got, dict):
            got = got.get("@id")
        if got != value:
            fail(f"context mapping mismatch for {key}: {got!r} != {value!r}")
    if ctx.get("bridge") != str(BRIDGE):
        fail("context bridge prefix mismatch")
    print("ok: context mappings")

    examples = parse_graph(EXAMPLES, "json-ld")
    print(f"ok: parsed JSON-LD examples ({len(examples)} triples)")
    alignment = parse_graph(ALIGNMENT_EXAMPLE, "turtle")
    print(f"ok: parsed alignment example ({len(alignment)} triples)")

    example_nodes = {s for s, _, _ in EXPECTED_EXAMPLE_TRIPLES}
    actual = set()
    for s, p, o in examples:
        if s in example_nodes and p in {
            RDF.type,
            BRIDGE.cddType,
            BRIDGE.psppDimension,
            BRIDGE.classifiedAs,
            BRIDGE.hasCorrespondence,
            BRIDGE.targetTerm,
            BRIDGE.correspondenceRelation,
            BRIDGE.groundingCoverage,
        }:
            actual.add((s, p, o))
    missing = EXPECTED_EXAMPLE_TRIPLES - actual
    extra = actual - EXPECTED_EXAMPLE_TRIPLES
    if missing:
        fail(f"missing example triples: {sorted(map(str, missing))[:3]} ...")
    if extra:
        fail(f"unexpected example triples: {sorted(map(str, extra))[:3]} ...")
    print("ok: example annotations/correspondence match expected graph")

    ttl_text = examples.serialize(format="turtle")
    roundtrip = Graph()
    roundtrip.parse(data=ttl_text, format="turtle")
    if not isomorphic(to_isomorphic(examples), to_isomorphic(roundtrip)):
        fail("JSON-LD and Turtle round-trip graphs are not isomorphic")
    print("ok: JSON-LD/Turtle round-trip isomorphic")

    required_terms = [
        BRIDGE.ConceptNode, BRIDGE.PSPPDimension, BRIDGE.CDDConceptType,
        BRIDGE.Correspondence, BRIDGE.CorrespondenceRelation, BRIDGE.GroundingCoverage,
        BRIDGE.AlignmentAssertion, BRIDGE.cddType, BRIDGE.psppDimension,
        BRIDGE.classifiedAs, BRIDGE.hasCorrespondence, BRIDGE.targetTerm,
        BRIDGE.correspondenceRelation, BRIDGE.groundingCoverage, BRIDGE.subject,
        BRIDGE.assertionKind, BRIDGE.justification, BRIDGE.reviewStatus,
        BRIDGE.sourceReference, BRIDGE.process, BRIDGE.structure, BRIDGE.property,
        BRIDGE.performance, BRIDGE.HAZARD, BRIDGE.CONSTRAINT, BRIDGE.SAFETY_FUNCTION,
        BRIDGE.cddConceptTypes, BRIDGE.exact, BRIDGE.broader, BRIDGE.narrower,
        BRIDGE.related, BRIDGE.full, BRIDGE.partial, BRIDGE.none,
    ]
    for term in required_terms:
        if (term, None, None) not in vocab and (None, None, term) not in vocab:
            fail(f"vocabulary missing term: {term}")
    print("ok: vocabulary contains required bridge terms")

    # Tier 1 must be separate: concept examples may point to OPB IRIs via annotation/correspondence,
    # but must not assert rdf:type to a placeholder/OPB class.
    for s, p, o in examples.triples((None, RDF.type, None)):
        if str(o).startswith("https://example.org/placeholder/opb/"):
            fail(f"concept example uses placeholder OPB IRI as rdf:type: {s} {o}")
    print("ok: concept examples contain no OPB typing assertions")

    # Tier 1 example must exist and carry justification/provenance.
    formal = list(alignment.triples((URIRef("https://example.org/concept/safety-function-braking-distance"), RDF.type, URIRef("https://example.org/placeholder/opb/OPB_PLACEHOLDER_PERFORMANCE_CLASS"))))
    if not formal:
        fail("alignment example missing formal rdf:type assertion")
    if not list(alignment.triples((None, RDF.type, BRIDGE.AlignmentAssertion))):
        fail("alignment example missing AlignmentAssertion record")
    if not list(alignment.triples((None, BRIDGE.justification, None))):
        fail("alignment example missing justification")
    print("ok: separate formal alignment example present")

    concept_data = examples + vocab
    conforms, _, report = validate(data_graph=concept_data, shacl_graph=shapes, inference='rdfs', abort_on_first=False, advanced=True)
    if not conforms:
        fail(f"SHACL validation failed for concept examples:\n{report}")
    print("ok: SHACL validates concept examples")

    alignment_data = alignment + vocab
    conforms, _, report = validate(data_graph=alignment_data, shacl_graph=shapes, inference='rdfs', abort_on_first=False, advanced=True)
    if not conforms:
        fail(f"SHACL validation failed for alignment example:\n{report}")
    print("ok: SHACL validates alignment example")

    # Profile must not import a real OPB ontology in-repo.
    imports = [str(o) for _, _, o in profile.triples((URIRef("https://wcgw.world/ns/bridge/alignment-profile"), URIRef("http://www.w3.org/2002/07/owl#imports"), None))]
    if any("bhi.washington.edu/OPB" in i for i in imports):
        fail("alignment profile imports OPB directly (not allowed in-repo)")
    if str(BRIDGE).rstrip('#') not in [i.rstrip('#') for i in imports]:
        fail("alignment profile must import bridge vocabulary")
    print("ok: alignment profile imports bridge only")

    print("PASS")


if __name__ == "__main__":
    main()
