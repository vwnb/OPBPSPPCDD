# OPBPSPPCDD

**OPBPSPPCDD** — a conceptual framework for physical semantics, PSPP classification, and constraint-driven design in engineering knowledge graphs.

## Status

**Phase One — conceptual specification (draft, for review, not for publication).**

This repository contains the Phase One conceptual specification only. It is **not** a released ontology, has no OWL/RDF serialization, no versioned namespace, and no permanent ontology identifiers. Nothing here certifies safety, functional safety, or regulatory compliance.

## Documents (`docs/`)

| Document | Purpose |
|---|---|
| [`framework.md`](docs/framework.md) | Defines OPBPSPPCDD as a framework: problem, components (OPB / PSPP / CDD), how they work together, non-claims |
| [`terminology.md`](docs/terminology.md) | Defines and distinguishes 14 core terms; flags 5 unresolved definitions |
| [`semantic-foundations.md`](docs/semantic-foundations.md) | OPB as a foundational component; BioPortal access rules; correspondence types; BFO/DOLCE/TUpper/UFO context |
| [`relationships.md`](docs/relationships.md) | Five relationship classes separated; four non-conflation rules |
| [`design-principles.md`](docs/design-principles.md) | 8 principles with status labels; 5 marked "requires human agreement" |
| [`scope-and-limitations.md`](docs/scope-and-limitations.md) | Six explicit distinctions; what the framework does not do; normative-claim flagging |
| [`case-study-recommendation.md`](docs/case-study-recommendation.md) | Open-source assessment of case-study candidates; only ISO 17757:2019 correspondence included (preliminary) |

## Key positions

- **OPB** is preserved as a foundational component for physical-semantics grounding (via NCBO BioPortal). OPB is not redefined, and no OPB classes or IRIs are invented.
- **PSPP** (PROCESS / STRUCTURE / PROPERTY / PERFORMANCE) is a classification, not a graph edge type.
- **CDD** (constraint-driven design) models engineering constraints as first-class, linkable artifacts.
- Classification, ontological relationships, constraint application, evidence/provenance, and external correspondence are kept strictly separate.
- Semantic equivalence is never claimed from shared terminology alone.
- All normative statements about ISO 17757:2019 that rest on repository evidence rather than the published standard text are flagged for verification.

## Open source

This repository is intended for open-source publication and independent technical review. All content is suitable for public redistribution under the MIT license. No proprietary, confidential, or personal material is included.

## Next steps

- Human review of the Phase One documents (several principles and definitions await agreement)
- Obtain a BioPortal API key to retrieve actual OPB terms for grounding examples
- Phase Two: machine-readable representation (mapping layer with document-local IDs, no permanent IRIs)

## Contact

Repository: https://github.com/vwnb/OPBPSPPCDD
Owner: Ville Kemppainen (vwnb)