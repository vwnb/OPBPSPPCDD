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

    rows = list(merged.query(QUERIES['engineering_envelope'].read_text()))
    if len(rows) != 1:
        die(f"engineering_envelope expected 1 row, got {len(rows)}")
    print("OK: engineering_envelope row present")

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

    print("PASS: worked-example datasets parsed, validated, and query checks passed")
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
