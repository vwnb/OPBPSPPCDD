#!/usr/bin/env python3
"""Validate Phase 2 bridge artifacts.

Checks:
- Turtle vocabulary parses.
- JSON-LD examples parse.
- Example JSON-LD produces the expected concept-node graph (same triples)
  when loaded directly and when loaded via a Turtle round-trip of the same data.
- Context resolves local term mappings to the expected bridge IRIs.

Exits nonzero on failure.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from rdflib import Graph, Literal, Namespace, RDF, URIRef
from rdflib.compare import isomorphic, to_isomorphic

ROOT = Path(__file__).resolve().parents[1]
TTL = ROOT / "rdf" / "opbpsppcdd-bridge.ttl"
CONTEXT = ROOT / "rdf" / "opbpsppcdd-bridge.context.jsonld"
EXAMPLES = ROOT / "rdf" / "examples" / "concept-examples.jsonld"

BRIDGE = Namespace("https://wcgw.world/ns/bridge#")
RDFS = Namespace("http://www.w3.org/2000/01/rdf-schema#")

# Version IRI for the bridge vocabulary.
# This is the owl:versionIRI value used in ontology declarations.
BRIDGE_VERSION = "https://wcgw.world/ns/bridge/1.0.0/"

EXPECTED_EXAMPLE_TRIPLES = {
    (
        URIRef("https://example.org/concept/hazard-unintended-braking"),
        RDF.type,
        BRIDGE.ConceptNode,
    ),
    (
        URIRef("https://example.org/concept/hazard-unintended-braking"),
        BRIDGE.cddType,
        BRIDGE.HAZARD,
    ),
    (
        URIRef("https://example.org/concept/hazard-unintended-braking"),
        BRIDGE.psppDimension,
        BRIDGE.process,
    ),
    (
        URIRef("https://example.org/concept/hazard-unintended-braking"),
        BRIDGE.classifiedAs,
        URIRef("https://example.org/placeholder/opb/OPB_PLACEHOLDER_PROCESS_TERM"),
    ),
    (
        URIRef("https://example.org/concept/constraint-max-speed"),
        RDF.type,
        BRIDGE.ConceptNode,
    ),
    (
        URIRef("https://example.org/concept/constraint-max-speed"),
        BRIDGE.cddType,
        BRIDGE.CONSTRAINT,
    ),
    (
        URIRef("https://example.org/concept/constraint-max-speed"),
        BRIDGE.psppDimension,
        BRIDGE.property,
    ),
    (
        URIRef("https://example.org/concept/constraint-max-speed"),
        BRIDGE.classifiedAs,
        URIRef("https://example.org/placeholder/opb/OPB_PLACEHOLDER_PROPERTY_TERM"),
    ),
    (
        URIRef("https://example.org/concept/safety-function-braking-distance"),
        RDF.type,
        BRIDGE.ConceptNode,
    ),
    (
        URIRef("https://example.org/concept/safety-function-braking-distance"),
        BRIDGE.cddType,
        BRIDGE.SAFETY_FUNCTION,
    ),
    (
        URIRef("https://example.org/concept/safety-function-braking-distance"),
        BRIDGE.psppDimension,
        BRIDGE.performance,
    ),
    (
        URIRef("https://example.org/concept/safety-function-braking-distance"),
        BRIDGE.classifiedAs,
        URIRef("https://example.org/placeholder/opb/OPB_PLACEHOLDER_PERFORMANCE_TERM"),
    ),
}


def fail(msg: str) -> None:
    print(f"FAIL: {msg}", file=sys.stderr)
    sys.exit(1)


def main() -> None:
    for path in (TTL, CONTEXT, EXAMPLES):
        if not path.exists():
            fail(f"missing file: {path}")

    vocab = Graph()
    try:
        vocab.parse(TTL, format="turtle")
    except Exception as e:  # noqa: BLE001
        fail(f"Turtle parse error: {e}")
    print(f"ok: parsed Turtle ({len(vocab)} triples)")

    try:
        context = json.loads(CONTEXT.read_text())
    except Exception as e:  # noqa: BLE001
        fail(f"JSON-LD context parse error: {e}")
    ctx = context.get("@context", {})
    required = {
        "ConceptNode": "bridge:ConceptNode",
        "cddType": "bridge:cddType",
        "psppDimension": "bridge:psppDimension",
        "classifiedAs": "bridge:classifiedAs",
        "process": "bridge:process",
        "structure": "bridge:structure",
        "property": "bridge:property",
        "performance": "bridge:performance",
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

    examples = Graph()
    try:
        examples.parse(EXAMPLES, format="json-ld")
    except Exception as e:  # noqa: BLE001
        fail(f"JSON-LD example parse error: {e}")
    print(f"ok: parsed JSON-LD examples ({len(examples)} triples)")

    # Focus on the bridge assertions for the three example nodes.
    example_nodes = {s for s, _, _ in EXPECTED_EXAMPLE_TRIPLES}
    actual = set()
    for s, p, o in examples:
        if s in example_nodes and (
            p in {RDF.type, BRIDGE.cddType, BRIDGE.psppDimension, BRIDGE.classifiedAs}
        ):
            actual.add((s, p, o))

    missing = EXPECTED_EXAMPLE_TRIPLES - actual
    extra = actual - EXPECTED_EXAMPLE_TRIPLES
    if missing:
        fail(f"missing example triples: {sorted(map(str, missing))[:3]} ...")
    if extra:
        fail(f"unexpected example triples: {sorted(map(str, extra))[:3]} ...")
    print("ok: example annotations match expected bridge graph")

    # Round-trip the example graph through Turtle to confirm serialisation stability.
    ttl_text = examples.serialize(format="turtle")
    roundtrip = Graph()
    roundtrip.parse(data=ttl_text, format="turtle")
    if not isomorphic(to_isomorphic(examples), to_isomorphic(roundtrip)):
        fail("JSON-LD and Turtle round-trip graphs are not isomorphic")
    print("ok: JSON-LD/Turtle round-trip isomorphic")

    # Sanity: vocab defines the referenced bridge terms.
    required_terms = [
        BRIDGE.ConceptNode,
        BRIDGE.PSPPDimension,
        BRIDGE.CDDConceptType,
        BRIDGE.cddType,
        BRIDGE.psppDimension,
        BRIDGE.classifiedAs,
        BRIDGE.process,
        BRIDGE.structure,
        BRIDGE.property,
        BRIDGE.performance,
        BRIDGE.HAZARD,
        BRIDGE.CONSTRAINT,
        BRIDGE.SAFETY_FUNCTION,
        BRIDGE.cddConceptTypes,
    ]
    for term in required_terms:
        if (term, None, None) not in vocab and (None, None, term) not in vocab:
            fail(f"vocabulary missing term: {term}")
    print("ok: vocabulary contains required bridge terms")

    # Ensure no rdf:type OPB-class axiom is asserted by this vocabulary/examples.
    for s, p, o in examples.triples((None, RDF.type, None)):
        if str(o).startswith("http://bhi.washington.edu/OPB#") or "opb" in str(o).lower() and "placeholder" in str(o).lower():
            # placeholder IRI is used as classifiedAs value, never as rdf:type object
            if p == RDF.type:
                fail(f"example uses placeholder/OPB IRI as rdf:type: {s} {o}")
    print("ok: no OPB typing assertions")

    print("PASS")


if __name__ == "__main__":
    main()
