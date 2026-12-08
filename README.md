# OPBPSPPCDD

**OPBPSPPCDD** — a conceptual framework for physical semantics, PSPP classification, and constraint-driven design in engineering knowledge graphs.

## Status

**Phase One — conceptual specification (draft, for review, not for publication).**

This repository contains the Phase One conceptual specification only. It is **not** a released ontology, has no OWL/RDF serialization, no versioned namespace, and no permanent ontology identifiers. Nothing here certifies safety, functional safety, or regulatory compliance.

## Documents (`docs/`)

| Document | Purpose |
|---|---|
| [`framework.md`](docs/framework.md) | Defines OPBPSPPCDD as a framework: problem, components (OPB / PSPP / CDD), how they work together, non-claims |
| [`terminology.md`](docs/terminology.md) | Defines and distinguishes 14 core terms; flags 5 unresolved definitions; classification cardinality |
| [`semantic-foundations.md`](docs/semantic-foundations.md) | OPB as external grounding vocabulary (not foundational to whole framework); BioPortal access rules; correspondence vocabulary as separate axes; BFO/DOLCE/TUpper/UFO context |
| [`relationships.md`](docs/relationships.md) | Five relationship classes separated; six non-conflation rules including three semantic operations |
| [`design-principles.md`](docs/design-principles.md) | 10 principles with status labels; 5 marked "requires human agreement" |
| [`scope-and-limitations.md`](docs/scope-and-limitations.md) | Six explicit distinctions; what the framework does not do; normative-claim flagging |
| [`case-study-recommendation.md`](docs/case-study-recommendation.md) | Open-source assessment of case-study candidates; only ISO 17757:2019 correspondence included (preliminary) |
| [`worked-example-engineering-system.md`](docs/worked-example-engineering-system.md) | End-to-end demonstration: PSPP classification, OPB grounding placeholder, constraint vs. requirement, edge direction, multi-axis correspondence |
| [`worked-example-agent-observability.md`](docs/worked-example-agent-observability.md) | Agent constraint observability: observation channel, violation timing, PSPP as agent–artifact links, multi-axis correspondence to public WCGW field note |
| [`worked-example-refund-observability.md`](docs/worked-example-refund-observability.md) | Companion to the agent observability example: a measured refund with a lost reply; observation, discriminability and enforcement kept distinct (proposed) |
| [`worked-example-medical-bridge.md`](docs/worked-example-medical-bridge.md) | ISO 14971 chain (hazard → hazardous situation → harm): PSPP classification, verified OPB candidates (mostly unsuitable), stored risk estimates, CDD constraint-edge gap, multi-axis correspondence with an exact permutation test of the OPB×PSPP table |

## Key positions

- **OPB** is the preferred external vocabulary for physical-semantics grounding — not foundational to the whole framework. OPB is not redefined, and no OPB classes or IRIs are invented.
- **PSPP** (PROCESS / STRUCTURE / PROPERTY / PERFORMANCE) is a classification, not a graph edge type. Cardinality (mandatory/optional, singular/multiple, exclusive/overlapping) is unresolved.
- **CDD** (constraint-driven design) models engineering constraints as first-class, linkable artifacts. Edge direction is always **dependent artifact → constraint**.
- Classification, ontological relationships, constraint application, evidence/provenance, and external correspondence are kept strictly separate.
- Semantic equivalence is never claimed from shared terminology alone.
- Correspondence uses separate axes (directional relation / grounding coverage / domain classification), not one flat enum.
- All normative statements about ISO 17757:2019 that rest on repository evidence rather than the published standard text are flagged for verification.

## Open source

This repository is intended for open-source publication and independent technical review. All content is suitable for public redistribution under the MIT license. No proprietary, confidential, or personal material is included.

## Next steps

- Human review of the Phase One documents (several principles and definitions await agreement)
- OPB terms are now retrieved and verified through BioPortal in the worked examples; grounding the remaining documents still needs a repository-side BioPortal API key
- Phase Two: machine-readable representation (mapping layer with document-local IDs, no permanent IRIs)

## Contact

Repository: https://github.com/vwnb/OPBPSPPCDD
Owner: Ville Kemppainen (vwnb)