# OPBPSPPCDD

**OPBPSPPCDD** — a conceptual framework for physical semantics, PSPP classification, and constraint-driven design in engineering knowledge graphs.

## Status

Working draft for review (not a released ontology, not a safety/compliance certification).

This repository contains:
- conceptual framework documentation (`docs/`);
- a draft RDF/OWL/JSON-LD/SHACL bridge vocabulary and worked-example datasets (`rdf/`);
- validation scripts (`scripts/`).

It has no versioned/published namespace or permanent ontology identifiers (the bridge uses a placeholder base IRI), and no real OPB class IRIs are asserted as OWL class typing. Nothing here certifies safety, functional safety, or regulatory compliance.

## Documents (`docs/`)

| Document | Purpose |
|---|---|
| [`framework.md`](docs/framework.md) | Framework definition: problem, components (OPB / PSPP / CDD), how they work together, non-claims |
| [`terminology.md`](docs/terminology.md) | Core terms, distinctions, and recorded design decisions (including PSPP bridge cardinality) |
| [`semantic-foundations.md`](docs/semantic-foundations.md) | OPB as external grounding vocabulary; provenance/recording rules; BFO/DOLCE/TUpper/UFO context |
| [`relationships.md`](docs/relationships.md) | Relationship classes and non-conflation rules |
| [`design-principles.md`](docs/design-principles.md) | Principles with status labels |
| [`scope-and-limitations.md`](docs/scope-and-limitations.md) | Scope, non-claims, and explicit distinctions |
| [`case-study-recommendation.md`](docs/case-study-recommendation.md) | Open-source case-study correspondence recommendation (preliminary ISO 17757:2019 correspondence) |
| [`worked-examples/`](docs/worked-examples/) | Canonical worked-example explanations, audit/mapping, and links to RDF/query evidence |
| [`phase-2-notes.md`](docs/phase-2-notes.md) | Historical record of Phase 2 bridge decisions |
| [`phase-3-notes.md`](docs/phase-3-notes.md) | Historical record of Phase 3 bridge/OPB-integration decisions |
| [`phase-4-notes.md`](docs/phase-4-notes.md) | Canonical worked-example dataset notes and cleanup record |

## Key positions

- **OPB** is the preferred external vocabulary for physical-semantics grounding — not foundational to the whole framework. OPB is not redefined, and no OPB classes or IRIs are invented.
- **PSPP** (PROCESS / STRUCTURE / PROPERTY / PERFORMANCE) is a classification, not a graph edge type. The bridge constraint is optional-but-functional (at most one `bridge:psppDimension` per concept node) while exclusivity/overlap remains a documented design choice.
- **CDD** (constraint-driven design) models engineering constraints as first-class, linkable artifacts. Edge direction is always **dependent artifact → constraint**.
- Classification, ontological relationships, constraint application, evidence/provenance, and external correspondence are kept strictly separate.
- Semantic equivalence is never claimed from shared terminology alone.
- Correspondence uses separate axes (directional relation / grounding coverage / domain classification), not one flat enum.

## RDF / validation artifacts (draft)

- `rdf/opbpsppcdd-bridge.ttl` — OWL bridge vocabulary (source of truth)
- `rdf/opbpsppcdd-bridge.context.jsonld` — JSON-LD context
- `rdf/opbpsppcdd-bridge.shapes.ttl` — SHACL shapes
- `rdf/opbpsppcdd-bridge-alignment-profile.ttl` — deployment profile importing bridge only (no OPB import/copy)
- `rdf/examples/concept-examples.jsonld` — Tier 2 qualified-correspondence examples
- `rdf/examples/opb-alignment-example.ttl` — Tier 1 formal alignment example (separate graph; placeholder OPB IRI)
- `rdf/examples/*.trig` + `*.jsonld` — canonical worked-example datasets (engineering, agent observability, medical device)
- `rdf/worked-example-vocab.ttl`, `rdf/worked-example-shapes.ttl`, `rdf/queries/*.rq` — worked-example vocab/shapes/queries
- `scripts/validate_phase2.py` — parse/mapping/SHACL/alignment-profile validation (`python3 scripts/validate_phase2.py`)
- `scripts/validate_worked_examples.py` — worked-example parse/SHACL/query/negative checks (`python3 scripts/validate_worked_examples.py`)

## Open work

Tracked in GitHub issues: https://github.com/vwnb/OPBPSPPCDD/issues

## Contact

Repository: https://github.com/vwnb/OPBPSPPCDD
Owner: Ville Kemppainen (vwnb)
