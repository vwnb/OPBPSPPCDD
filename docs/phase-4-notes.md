# Phase 4 Notes: Canonical Worked-Example Datasets

## Objective

Phase 4 makes the three worked examples canonical, machine-readable, and reviewable without forcing domain semantics into the bridge core.

## Artifacts added

- `docs/worked-examples/audit.md` — item-by-item audit and mapping decision.
- `rdf/worked-example-vocab.ttl` — small shared extension for provenance/epistemic/review/analysis records.
- `rdf/examples/engineering-system.trig` — canonical engineering dataset (TriG named graphs).
- `rdf/examples/engineering-system.jsonld` — JSON-LD companion export.
- `rdf/examples/agent-observability.trig` — canonical agent-observability dataset.
- `rdf/examples/agent-observability.jsonld` — JSON-LD companion.
- `rdf/examples/medical-device.trig` — canonical medical-device dataset.
- `rdf/examples/medical-device.jsonld` — JSON-LD companion.
- `rdf/worked-example-shapes.ttl` — SHACL shapes for dataset/provenance/epistemic/risk distinctions.
- `rdf/queries/*.rq` — framework and example-specific SPARQL checks.
- `scripts/validate_worked_examples.py` — parse + SHACL + SPARQL verification.
- `docs/worked-examples/*.md` — human-readable explanations.

## Modeling decisions

- **TriG is canonical.** It preserves named-graph separation (`metadata`, `model`, `correspondences`, `provenance`/`observability`/`analysis`).
- **JSON-LD is a companion interchange view** generated from the same graph data.
- **Core bridge unchanged.** Domain relations stay in domain namespaces (`eng:`, `ag:`, `med:`). No OPB axioms/classes imported.
- **OPB handling.** Engineering uses recorded lookup/no-match/candidate-rejected records only. Medical uses verified BioPortal OPB IRIs as `bridge:Correspondence` targets with review status/coverage; no `rdf:type` to OPB classes.
- **Epistemic distinction (agent example).** Dataset explicitly separates agent-observable evidence, harness-known facts, actually measured results (none), and proposed/hypothesized claims.
- **Risk distinction (medical example).** Hazard/hazardous situation/harm/control/requirement/verification/test-case/risk-estimate nodes are distinct; test cases are `not_executed`; benefit-risk analysis is `unaccepted_draft`.
- **Engineering distinction.** Operating envelope is a constraint node with parameter values; requirement is a separate node that `eng:refinesConstraint` the envelope; safety function `eng:dependsOn` envelope.

## Validation / tests

Run:

```bash
python3 scripts/validate_phase2.py
python3 scripts/validate_worked_examples.py
```

SPARQL checks demonstrate:

- framework inventory across all examples uses `bridge:ConceptNode` / `bridge:cddType` / `bridge:psppDimension`;
- engineering envelope query returns constraint parameters + refining requirement + depending function;
- agent query returns all required epistemic boundaries (`design-variable`, `not_observed`, `hypothesized`);
- medical query returns hazard->situation->harm traces with initial/residual estimates and controls;
- cross-example query uses the same bridge-level terms without changing core vocabulary.

## Cleanup proposal (no deletions/rewrites performed)

| Existing file | Recommendation | Rationale | Info-loss/preservation note |
|---|---|---|---|
| `docs/worked-example-engineering-system.md` | Retain, reduce later | Human narrative and motivation still useful; semantic data now canonical in `rdf/examples/engineering-system.trig` | Before reduction, preserve ISO wording caution, scenario parameter values, and lookup-result notes (all carried in RDF/Markdown page). |
| `docs/worked-example-agent-observability.md` | Retain, reduce later | Field-note context and rationale valuable; proposed/observed split is now machine-readable | Before reduction, preserve source URL/status, controlled-variable table, and non-claims (carried in RDF/Markdown page). |
| `docs/worked-example-medical-bridge.md` | Retain, reduce later | Contains detailed review rationale and verified OPB lookup provenance; RDF carries structured records but not every narrative critique | Do not replace until review findings 1-11 and OPB provenance text are preserved in linked review notes/RDF findings. |
| `docs/phase-2-notes.md` | Retain | Historical decision record. | N/A. |
| `docs/phase-3-notes.md` | Retain; append Phase 4 pointer only if needed | Decision record for bridge model. | N/A. |

## Known limits

- Medical risk estimates, analysis result, and review findings are represented as recorded example data, not clinical/regulatory conclusions.
- Agent example intentionally contains no measured run results.
- JSON-LD companion files are graph exports; TriG remains authoritative for named-graph boundaries.
