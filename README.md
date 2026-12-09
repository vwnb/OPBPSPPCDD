# OPBPSPPCDD

**OPBPSPPCDD** — a conceptual framework for physical semantics, PSPP classification, and constraint-driven design in engineering knowledge graphs.

## Status

**Phase One conceptual specification + Phase 2/3 draft bridge artifacts (for review, not for publication).**

This repository contains the Phase One conceptual specification and draft Phase 2/3 RDF/OWL/SHACL bridge artifacts. It is **not** a released ontology, has no versioned/published namespace or permanent ontology identifiers (the bridge uses a placeholder base IRI), and no real OPB class IRIs are asserted. Nothing here certifies safety, functional safety, or regulatory compliance.

## Documents (`docs/`)

| Document | Purpose |
|---|---|
| [`framework.md`](docs/framework.md) | Defines OPBPSPPCDD as a framework: problem, components (OPB / PSPP / CDD), how they work together, non-claims |
| [`terminology.md`](docs/terminology.md) | Defines and distinguishes 14 core terms; flags unresolved definitions; classification cardinality (PSPP cardinality resolved in Phase 3 bridge) |
| [`semantic-foundations.md`](docs/semantic-foundations.md) | OPB as external grounding vocabulary (not foundational to whole framework); BioPortal access rules; correspondence vocabulary as separate axes; BFO/DOLCE/TUpper/UFO context |
| [`relationships.md`](docs/relationships.md) | Five relationship classes separated; six non-conflation rules including three semantic operations |
| [`design-principles.md`](docs/design-principles.md) | 10 principles with status labels; 5 marked "requires human agreement" |
| [`scope-and-limitations.md`](docs/scope-and-limitations.md) | Six explicit distinctions; what the framework does not do; normative-claim flagging |
| [`case-study-recommendation.md`](docs/case-study-recommendation.md) | Open-source assessment of case-study candidates; only ISO 17757:2019 correspondence included (preliminary) |
| [`worked-example-engineering-system.md`](docs/worked-example-engineering-system.md) | End-to-end demonstration: PSPP classification, OPB grounding placeholder, constraint vs. requirement, edge direction, multi-axis correspondence |
| [`worked-example-agent-observability.md`](docs/worked-example-agent-observability.md) | Agent constraint observability: observation channel, violation timing, PSPP as agent–artifact links, multi-axis correspondence to public WCGW field note |
| [`worked-example-medical-bridge.md`](docs/worked-example-medical-bridge.md) | ISO 14971 chain (hazard → hazardous situation → harm): PSPP classification, verified OPB candidates (mostly unsuitable), stored risk estimates, CDD constraint-edge gap, multi-axis correspondence with an exact permutation test of the OPB×PSPP table |
| [`phase-2-notes.md`](docs/phase-2-notes.md) | Phase 2 bridge vocabulary decisions (annotation-only bridge); marked superseded where Phase 3 evolves it |
| [`phase-3-notes.md`](docs/phase-3-notes.md) | Phase 3 OWL/SHACL bridge evolution and 3-tier OPB integration model (formal alignment / qualified correspondence / WCGW-native) |

## Key positions

- **OPB** is the preferred external vocabulary for physical-semantics grounding — not foundational to the whole framework. OPB is not redefined, and no OPB classes or IRIs are invented.
- **PSPP** (PROCESS / STRUCTURE / PROPERTY / PERFORMANCE) is a classification, not a graph edge type. Phase One left cardinality unresolved; Phase 3 resolves the bridge constraint as optional-but-functional (at most one `bridge:psppDimension` per concept node) while keeping exclusivity/overlap as a documented design choice.
- **CDD** (constraint-driven design) models engineering constraints as first-class, linkable artifacts. Edge direction is always **dependent artifact → constraint**.
- Classification, ontological relationships, constraint application, evidence/provenance, and external correspondence are kept strictly separate.
- Semantic equivalence is never claimed from shared terminology alone.
- Correspondence uses separate axes (directional relation / grounding coverage / domain classification), not one flat enum.
- All normative statements about ISO 17757:2019 that rest on repository evidence rather than the published standard text are flagged for verification.

## Open source

This repository is intended for open-source publication and independent technical review. All content is suitable for public redistribution under the MIT license. No proprietary, confidential, or personal material is included.

## RDF / validation artifacts (draft)

- `rdf/opbpsppcdd-bridge.ttl` — OWL bridge vocabulary (source of truth)
- `rdf/opbpsppcdd-bridge.context.jsonld` — JSON-LD context
- `rdf/opbpsppcdd-bridge.shapes.ttl` — SHACL shapes
- `rdf/opbpsppcdd-bridge-alignment-profile.ttl` — deployment profile importing bridge only (no OPB import/copy)
- `rdf/examples/concept-examples.jsonld` — Tier 2 qualified-correspondence examples
- `rdf/examples/opb-alignment-example.ttl` — Tier 1 formal alignment example (separate graph; placeholder OPB IRI)
- `scripts/validate_phase2.py` — parse/mapping/SHACL/alignment-profile validation (`python3 scripts/validate_phase2.py`)

## Next steps

- Human review of Phase One/2/3 documents and the resolved PSPP-cardinality design decision
- OPB terms are now retrieved and verified through BioPortal in the worked examples; grounding the remaining documents still needs a repository-side BioPortal API key
- Add verified real OPB alignments (with BioPortal provenance) in a separate alignment graph only where justified
- Decide versioned IRIs/context publication URL and stronger deployment/reasoning profiles

## Contact

Repository: https://github.com/vwnb/OPBPSPPCDD
Owner: Ville Kemppainen (vwnb)