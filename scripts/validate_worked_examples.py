#!/usr/bin/env python3
"""Validate worked-example datasets (Phase 4)."""
from __future__ import annotations
from pathlib import Path
import sys

REPO = Path(__file__).resolve().parents[1]
BRIDGE = REPO / "rdf" / "opbpsppcdd-bridge.ttl"
BRIDGE_SHAPES = REPO / "rdf" / "opbpsppcdd-bridge.shapes.ttl"
WE_VOCAB = REPO / "rdf" / "worked-example-vocab.ttl"
WE_SHAPES = REPO / "rdf" / "worked-example-shapes.ttl"
EXAMPLES = [
    REPO / "rdf" / "examples" / "engineering-system.trig",
    REPO / "rdf" / "examples" / "agent-observability.trig",
    REPO / "rdf" / "examples" / "medical-device.trig",
]
QUERIES = {
    "framework_inventory": REPO / "rdf/queries/framework_inventory.rq",
    "engineering_envelope": REPO / "rdf/queries/engineering_envelope.rq",
    "agent_observability": REPO / "rdf/queries/agent_observability.rq",
    "medical_risk_trace": REPO / "rdf/queries/medical_risk_trace.rq",
    "cross_example_bridge_terms": REPO / "rdf/queries/cross_example_bridge_terms.rq",
}

def die(msg: str) -> None:
    print(f"FAIL: {msg}")
    sys.exit(1)

def parse_graph(rdflib, path: Path, fmt: str | None = None):
    g = rdflib.Graph()
    g.parse(path.as_posix(), format=fmt)
    return g

def parse_dataset(rdflib, path: Path):
    ds = rdflib.Dataset()
    ds.parse(path.as_posix(), format="trig")
    return ds

def main() -> int:
    try:
        import rdflib
        from pyshacl import validate
    except Exception as e:
        die(f"missing dependency: {e}. Install with: python3 -m pip install rdflib pyshacl")

    for p in [BRIDGE, BRIDGE_SHAPES, WE_VOCAB, WE_SHAPES, *EXAMPLES, *QUERIES.values()]:
        if not p.exists():
            die(f"missing file: {p}")

    bridge = parse_graph(rdflib, BRIDGE, "turtle")
    bridge_shapes = parse_graph(rdflib, BRIDGE_SHAPES, "turtle")
    we_vocab = parse_graph(rdflib, WE_VOCAB, "turtle")
    we_shapes = parse_graph(rdflib, WE_SHAPES, "turtle")

    # Merge all examples into one dataset graph for cross-example query.
    merged = rdflib.Dataset()
    for ex in EXAMPLES:
        ds = parse_dataset(rdflib, ex)
        for ctx in ds.graphs():
            for t in ctx:
                merged.graph(ctx.identifier).add(t)
        print(f"OK: parsed {ex.relative_to(REPO)} ({len(ds)} quads total incl. default graph)")

    # SHACL: bridge shapes against bridge+vocab+data; worked-example shapes against same.
    data_graph = rdflib.Graph()
    for t in bridge: data_graph.add(t)
    for t in we_vocab: data_graph.add(t)
    for ctx in merged.graphs():
        for t in ctx:
            data_graph.add(t)

    conforms, _, text = validate(data_graph=data_graph, shacl_graph=bridge_shapes, inference='rdfs', abort_on_first=False, allow_infos=True, allow_warnings=True)
    print("OK: bridge SHACL conforms" if conforms else "FAIL: bridge SHACL\n" + text)
    if not conforms:
        return 1

    conforms2, _, text2 = validate(data_graph=data_graph, shacl_graph=we_shapes, inference='rdfs', abort_on_first=False, allow_infos=True, allow_warnings=True)
    print("OK: worked-example SHACL conforms" if conforms2 else "FAIL: worked-example SHACL\n" + text2)
    if not conforms2:
        return 1

    # Query checks
    q_inventory = QUERIES['framework_inventory'].read_text()
    rows = list(merged.query(q_inventory))
    if len(rows) < 20:
        die(f"framework_inventory returned too few rows: {len(rows)}")
    print(f"OK: framework_inventory rows={len(rows)}")

    eng_rows = list(merged.query(QUERIES['engineering_envelope'].read_text()))
    if len(eng_rows) != 1:
        die(f"engineering_envelope expected 1 row, got {len(eng_rows)}")
    r = eng_rows[0]
    if str(r.envelope) != 'https://wcgw.world/examples/engineering-system#OperatingEnvelope':
        die(f"engineering_envelope bound wrong envelope: {r.envelope}")
    if str(r.function) != 'https://wcgw.world/examples/engineering-system#SpeedLimitingFunction':
        die(f"engineering_envelope bound wrong function: {r.function}")
    if str(r.req) != 'https://wcgw.world/examples/engineering-system#SpeedLimitingRequirement':
        die(f"engineering_envelope bound wrong requirement: {r.req}")
    print("OK: engineering_envelope row present and semantically bound")

    rows = list(merged.query(QUERIES['agent_observability'].read_text()))
    statuses = {str(r.status) for r in rows}
    required = {'design-variable','not_observed','hypothesized'}
    if not required.issubset(statuses):
        die(f"agent_observability missing epistemic statuses: {required - statuses}")
    print(f"OK: agent_observability rows={len(rows)} statuses={sorted(statuses)}")

    rows = list(merged.query(QUERIES['medical_risk_trace'].read_text()))
    if len(rows) < 4:
        die(f"medical_risk_trace too few rows: {len(rows)}")
    # must include unacceptable residual/initial distinctions
    phases = {str(r.phase) for r in rows if r.phase}
    if not {'initial','residual'}.issubset(phases):
        die(f"medical_risk_trace missing phases: {phases}")
    print(f"OK: medical_risk_trace rows={len(rows)} phases={sorted(phases)}")

    rows = list(merged.query(QUERIES['cross_example_bridge_terms'].read_text()))
    graphs = {str(r.g) for r in rows}
    expected_graphs = {
        'https://wcgw.world/examples/engineering-system#model',
        'https://wcgw.world/examples/agent-observability#model',
        'https://wcgw.world/examples/medical-device#model',
    }
    if not expected_graphs.issubset(graphs):
        die(f"cross_example_bridge_terms missing graphs: {expected_graphs - graphs}")
    print(f"OK: cross_example_bridge_terms graphs={len(graphs)}")

    # Graph-boundary checks (TriG named graph semantics preserved)
    from rdflib import URIRef
    from rdflib.namespace import RDF
    BR = 'https://wcgw.world/ns/bridge#'
    WE = 'https://wcgw.world/ns/worked-examples#'
    def g(name):
        return merged.graph(URIRef(name))
    # metadata graph must not contain ConceptNode triples
    for ex, meta in [
        ('engineering-system','https://wcgw.world/examples/engineering-system#metadata'),
        ('agent-observability','https://wcgw.world/examples/agent-observability#metadata'),
        ('medical-device','https://wcgw.world/examples/medical-device#metadata'),
    ]:
        if any(g(meta).subjects(RDF.type, URIRef(BR+'ConceptNode'))):
            die(f"{ex} metadata graph contains ConceptNode")
    # correspondences must live in correspondences graph
    for ex, corr in [
        ('engineering-system','https://wcgw.world/examples/engineering-system#correspondences'),
        ('agent-observability','https://wcgw.world/examples/agent-observability#correspondences'),
        ('medical-device','https://wcgw.world/examples/medical-device#correspondences'),
    ]:
        if not any(g(corr).subjects(RDF.type, URIRef(BR+'Correspondence'))):
            die(f"{ex} correspondences graph missing Correspondence records")
        if any(g(corr).subjects(RDF.type, URIRef(BR+'ConceptNode'))):
            die(f"{ex} correspondences graph contains ConceptNode")
    print("OK: named-graph boundaries hold (metadata/model/correspondences separated)")

    # Negative checks: no OPB class typing assertions and no formal alignment assertions in worked examples
    opb_type_triples = []
    for s,p,o in data_graph.triples((None, RDF.type, None)):
        if str(o).startswith('http://purl.obolibrary.org/obo/OPB_'):
            opb_type_triples.append((s,o))
    if opb_type_triples:
        die(f"found forbidden OPB rdf:type assertions: {opb_type_triples[:3]}")
    if any(merged.subjects(RDF.type, URIRef(BR+'AlignmentAssertion'))):
        die("worked examples must not contain Tier 1 AlignmentAssertion instances")
    # correspondence targetTerm must not be interpreted as rdf:type mapping
    bad = list(merged.query('''
      PREFIX bridge: <https://wcgw.world/ns/bridge#>
      SELECT ?node ?opb WHERE {
        GRAPH ?g { ?node a bridge:ConceptNode ; bridge:hasCorrespondence ?c . ?c bridge:targetTerm ?opb . }
        FILTER(STRSTARTS(STR(?opb),"http://purl.obolibrary.org/obo/OPB_"))
        ?node a ?opb .
      }'''))
    if bad:
        die(f"correspondence leaked into rdf:type assertion: {bad[:1]}")
    print("OK: no OPB rdf:type leakage / no Tier 1 alignment assertions in examples")

    print("PASS: worked-example datasets parsed, validated, and query checks passed")
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
