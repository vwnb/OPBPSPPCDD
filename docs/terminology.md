# OPBPSPPCDD — Terminology

**Phase One draft — for review, not for publication.** Defines and distinguishes the core terms of OPBPSPPCDD. Each entry carries a source status and flags ambiguities or unresolved definitions. Unresolved items are deliberately left open unless a later phase records an explicit design decision (noted below).

## Status labels used in this document

- **[Sourced]** — grounded in the inspected workspace evidence (the OPB↔ISO 17757 correspondence draft and the WCGW files it references).
- **[Proposed]** — introduced by this framework; not yet agreed.
- **[Implementation]** — describes the WCGW implementation context; not a universal framework rule.
- **[Unresolved]** — definition or boundary not yet settled; human decision required.

## 1. Term definitions

| Term | Working definition | Source status | Ambiguities / unresolved |
|---|---|---|---|
| **OPB** | The Ontology of Physics for Biology (BioPortal ontology ID `OPB`): an ontology of physics/biophysics-leaning terms accessed via the NCBO BioPortal REST API; OPB term IRIs are attached to graph concepts/relations as `opbTerm` metadata. | [Sourced] OPB role, BioPortal access and API key requirement from WCGW docs/code | Which OPB classes suit which engineering concepts; no OPB classes enumerated anywhere in the framework; specific IRIs must be verified live via BioPortal |
| **PSPP** | A four-dimension classification scheme (PROCESS, STRUCTURE, PROPERTY, PERFORMANCE) applied to concepts as a classification field. | [Sourced] Prisma `Concept.psppDimension` enum; [Proposed] framework-level gloss | Whether PSPP may classify relations (code supports `Relation.opbTerm` but PSPP-on-relations is not settled). Cardinality was unresolved in Phase One and is resolved for the Phase 3 bridge as optional+functional (see section 3). |
| **Process** | A PSPP dimension denoting something that occurs in time or unfolds through stages. A process is distinct from a function (purpose-driven role), an activity (agent-driven action), and a behaviour (observed system response). | [Proposed] | Boundary with function, activity, and behaviour not settled; whether a control-loop execution is a process or an activity is unresolved |
| **Structure** | A PSPP dimension denoting an entity, component, or physical arrangement. A structure is distinct from an "item" (a system-of-interest as a whole) and an "architecture" (an arrangement of structures with interfaces). | [Proposed] | Boundary with "item" / "architecture" concepts from engineering practice not settled |
| **Property** | A PSPP dimension denoting a quality or quantity that inheres in something (e.g. speed, mass, visibility). A property is a characteristic of an entity, not an outcome or assessment. | [Proposed] | Examples such as "speed" or "visibility" need OPB term verification before use; boundary with performance (a system-level assessment) is unresolved |
| **Performance** | A PSPP dimension denoting a system-level assessment or observed outcome (e.g. braking distance achieved, fault-detection rate). Performance is distinct from a property: it is not an inherent quality of an entity but a measured or evaluated result of operation. Whether performance is a kind of property, an outcome of a process, or a separate category is not yet settled. | [Proposed] | Not illustrated with verified examples in evidence; relationship to property and process unresolved |
| **Constraint** | An explicit, named, linkable requirement on permissible values, conditions or behaviours, modelled as a first-class artifact (CONSTRAINT concept). The dependency link always runs **from the dependent artifact to the constraint** (e.g. `SAFETY_FUNCTION → DEPENDS_ON → OPERATING_ENVELOPE_CONSTRAINT`); a constraint never points to the things that depend on it. A constraint is distinct from a requirement (a stipulated condition that must be satisfied), a limit (a boundary value), an assumption (a condition believed to hold), and an operating condition (a parameter of the operational context). A constraint may incorporate any of these, but the constraint artifact itself is the linkable thing that other artifacts depend on. | [Implementation] WCGW operating-envelope pattern (CONSTRAINT node, `DEPENDS_ON` link) | Whether all constraints are safety-relevant; whether "constraint" subsumes requirements, limits, and conditions equally |
| **Constraint-driven design (CDD)** | The design practice in which engineering constraints are explicit first-class artifacts with traceability to the artifacts depending on them and to evidence. | [Proposed] | Extent of CDD beyond the operating-envelope pattern not defined |
| **Physical semantics** | Meaning of a concept grounded in physical quantities, processes or entities, preferably via an OPB term verified through BioPortal with provenance. | [Proposed] | No threshold for "sufficient grounding" defined |
| **Concept** | A node/entry in the knowledge graph denoting an item of engineering or safety knowledge (e.g. ITEM, HAZARD, SAFETY_FUNCTION, CONSTRAINT). | [Implementation] WCGW Concept model | Framework does not define its own concept type system; reuses implementation vocabulary as examples only |
| **Relation** | A labelled edge between concepts (e.g. MITIGATES, REFINES, DEPENDS_ON); relation semantics are distinct from PSPP classification. | [Implementation] WCGW RelationType usage | Framework does not fix a universal relation vocabulary |
| **Correspondence** | A documented, provenance-bearing assertion relating a framework concept/constraint to an item of an external vocabulary or a standard clause; typed (exact / partial / related / none / engineering-only). | [Proposed] type vocabulary | Correspondence type definitions and thresholds not yet calibrated |
| **Evidence** | An artifact (test case, test result, verification report, validation report, proof test) linked to requirements or functions to support a claim. | [Sourced] WCGW ISO 17757 checks | Evidence sufficiency criteria not defined |
| **Provenance** | Source attribution attached to mapping and OPB-assignment claims: standard, clause/section (when verified), repo path, code location, lookup service, reviewer, date. | [Proposed] | Exact metadata schema deferred to Phase Two |

## 2. Unresolved definitions

The following definitions are explicitly **not** settled in Phase One:

1. **OPB class suitability.** No OPB class is asserted as corresponding to any ISO 17757 concept. Suitability must be established case by case through live BioPortal lookup and human review.
2. **PSPP on relations.** The WCGW data model supports `Relation.opbTerm` but does not clearly support a PSPP dimension on relations; the framework takes no position yet.
3. **Constraint scope.** Whether "constraint" covers operating envelopes, speed limits, zone policies, and functional conditions uniformly is unresolved.
4. **Normative clause references.** References to ISO 17757:2019 clauses are not verifiable from the inspected workspace (normative text not present) and are flagged for verification against the published standard.
5. **Relation vocabulary.** Whether MITIGATES/REFINES/DEPENDS_ON/VALIDATES are framework-level relation types or WCGW implementation specifics is unresolved.

## 3. Classification cardinality

Phase One left PSPP cardinality unresolved. **Phase 3 design decision (recorded, still reviewable):** in the bridge vocabulary/SHACL profile, `bridge:psppDimension` is **optional but functional** (at most one per concept node) for a given concept-node record.

- **Mandatory or optional** — optional in Phase 3 bridge (a node may omit `psppDimension`).
- **Singular or multiple** — singular/functional in Phase 3 bridge (`maxCount 1`).
- **Exclusive or overlapping** — modeled as one selected dimension value per node (exclusive choice in the bridge record); whether a domain concept may legitimately require multiple PSPP aspects remains a broader modeling question for review.

This resolves the Phase 3 machine-readable bridge constraint only; it does not settle every future domain-modeling case.

## 4. Rule on terminology

Never define OPB classes, IRIs, or definitions from memory or shared terminology. OPB content enters the framework only through verified BioPortal lookups, with the source IRI, label, definition and access metadata recorded. Shared words (e.g. "property", "process") between PSPP and OPB do not imply equivalence.

