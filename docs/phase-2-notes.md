# Phase 2 Notes — OPBPSPPCDD Bridge Vocabulary

**Status:** Phase 2 historical record (machine-readable bridge representation). This records the original Phase 2 decisions. **Phase 3 supersedes parts of this note** (OWL/SHACL evolution and the 3-tier OPB integration model): see `docs/phase-3-notes.md`. The Phase 2 artifacts remain valid as the baseline; where this file says "deferred to Phase 3" or describes the annotation-only design as the whole strategy, treat Phase 3 notes as the current draft.

## What Phase 2 is

A small cross-ontological bridge vocabulary (RDF/JSON-LD) that defines how OPB, PSPP, and CDD annotations are carried on a concept node in a constraint-driven design or safety-case graph.

Phase 2 is:
- a bridge/cross-ontological layer;
- a minimal set of classes and properties for annotation;
- machine-readable (Turtle source of truth + JSON-LD context + JSON-LD examples).

Phase 2 is not:
- a redefinition of OPB, PSPP, or CDD;
- a mapping of individual domain concepts to IRIs;
- a model of PSPP/CDD content beyond the annotation pattern;
- a relation vocabulary for the host graph.

## Deliverables

- `rdf/opbpsppcdd-bridge.ttl` — vocabulary (Turtle, source of truth)
- `rdf/opbpsppcdd-bridge.context.jsonld` — JSON-LD context mapping short names to IRIs
- `rdf/examples/concept-examples.jsonld` — example concept nodes
- `scripts/validate_phase2.py` — parse + graph-equivalence check (rdflib)
- `docs/phase-2-notes.md` — this file

## Design decisions (Phase 2, fixed at the time; some evolved in Phase 3)

1. **OPB link is annotation-only, not typing (Phase 2 baseline).**
   - Property: `bridge:classifiedAs`.
   - It is a plain annotation-style property (`rdf:Property`, `owl:AnnotationProperty`), not `rdf:type`.
   - A concept node is not made an instance of an OPB class by this property.
   - Rationale: avoid OWL class-membership consequences in Phase 2. **Phase 3 evolution:** `classifiedAs` remains a weak annotation pointer, but Phase 3 adds a 3-tier OPB integration model (Tier 1 formal alignment in a separate graph/file, Tier 2 qualified correspondence, Tier 3 WCGW-native relations). See `docs/phase-3-notes.md`.

2. **No relations between concepts.**
   - The bridge vocabulary defines no edge/relation types between concept nodes.
   - Host systems keep their own relation types (e.g. DEPENDS_ON, MITIGATES).

3. **No PSPP ordering / edge-direction rules (still deferred).**
   - The PSPP ordering (process, structure, property, performance) is not encoded.
   - Edge-direction / constraint-direction rules are not encoded.
   - This remains deferred beyond Phase 3 (Phase 3 added cardinality/type/profile SHACL shapes, not PSPP ordering or host-graph edge-direction constraints).

4. **Stable, human-readable IRIs; single namespace.**
   - Base (placeholder, change in one place): `https://wcgw.world/ns/bridge#`
   - Style: hash namespace (consistent throughout).
   - Prefix: `bridge:`.

5. **Minimal vocabulary.**
   - Every term has `rdfs:label` and a one-sentence `rdfs:comment`.
   - Only the four PSPP dimensions are defined as individuals in this vocabulary.
   - OPB terms are external pointers only; no OPB classes/IRIs are invented, copied, or restated.

6. **CDD concept types are extensible.**
   - `bridge:CDDConceptType` is a small class (subclass of `skos:Concept`).
   - `bridge:cddConceptTypes` is a `skos:ConceptScheme`.
   - Example members included only where needed (`HAZARD`, `CONSTRAINT`, `SAFETY_FUNCTION`).
   - New types (e.g. HARM, SAFETY_GOAL, ASSUMPTION, TEST_CASE, requirement types) are added as scheme members without changing vocabulary logic.

7. **No OPB IRIs fabricated.**
   - Examples use clearly marked placeholder IRIs under `https://example.org/placeholder/opb/...`.
   - Real OPB IRIs must come from verified BioPortal lookups.

## Term summary

| Term | Kind | Purpose |
|---|---|---|
| `bridge:ConceptNode` | Class | Graph node carrying bridge annotations |
| `bridge:PSPPDimension` | Class | Class of PSPP dimensions (4 members only) |
| `bridge:CDDConceptType` | Class | Extensible CDD concept-type class/scheme member type |
| `bridge:cddType` | Annotation property | Concept node -> CDD concept type |
| `bridge:psppDimension` | Annotation property | Concept node -> PSPP dimension |
| `bridge:classifiedAs` | Annotation property | Concept node -> external OPB IRI pointer (weak, no `rdf:type`) |
| `bridge:process` | Individual | PSPP dimension |
| `bridge:structure` | Individual | PSPP dimension |
| `bridge:property` | Individual | PSPP dimension |
| `bridge:performance` | Individual | PSPP dimension |
| `bridge:cddConceptTypes` | Concept scheme | Extensible scheme for CDD concept types |
| `bridge:HAZARD` | CDD type concept | Example CDD type |
| `bridge:CONSTRAINT` | CDD type concept | Example CDD type |
| `bridge:SAFETY_FUNCTION` | CDD type concept | Example CDD type |

## Open questions for Phase 3

1. **Tighten the OPB link?**
   - Keep `bridge:classifiedAs` as weak annotation, or introduce a stronger property with defined semantics?
   - Should the value be constrained to an IRI pattern / OPB namespace? (Only with verified OPB IRIs.)

2. **SHACL shapes for PSPP.**
   - Enforce exactly one `bridge:psppDimension` per `ConceptNode` where present?
   - Enforce dimension value is one of the four defined individuals?
   - Encode PSPP ordering/edge-direction rules as SHACL constraints (deferred from Phase 2).

3. **CDD type control.**
   - Keep SKOS scheme open/extensible, or publish a versioned controlled list?
   - Add `skos:notation`, hierarchy, or alignment to host-system type enums?

4. **Bridge relations (if ever needed).**
   - Are inter-concept relations ever needed in this bridge layer, or do they remain host-system-only?
   - If needed, how to align with existing host relation types without redefining them?

5. **Cardinality and validation policy.**
   - Is `cddType` required, optional, or conditional per node kind?
   - Is `classifiedAs` optional/multi-valued (multiple OPB pointers)?
   - Should validation be closed-world (SHACL) per deployment profile?

6. **Provenance for OPB annotations.**
   - How to record OPB lookup provenance (BioPortal version, date, reviewer, label/definition snapshot) alongside `classifiedAs`?
   - Use RDF reification, named graphs, or separate provenance records?

7. **JSON-LD profile / publishing.**
   - Publish context at a stable URL?
   - Add versioned vocabulary IRI and content negotiation for Turtle/JSON-LD?
