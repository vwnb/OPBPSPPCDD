# OPBPSPPCDD — Worked Semantic Example

**Phase One draft — for review, not for publication.** An end-to-end worked example showing the framework in operation: PSPP classification, OPB grounding (placeholder), constraint vs. requirement distinction, constraint edge direction, and a multi-axis correspondence record.

**No OPB terms are invented.** Where an OPB term would be needed, the record shows a clearly marked placeholder requiring live BioPortal lookup.

## Scenario

An autonomous machine must operate within a defined operating envelope: route, zone, speed limit, visibility minimum, and communications availability. A safety function (speed limiting) relies on that envelope.

## 1. Concepts and PSPP classification

| Concept | PSPP dimension | Rationale |
|---|---|---|
| Operating envelope | (not classified — it is a constraint artifact, not a physical aspect) | Constraint artifacts are not classified by PSPP; PSPP classifies what a concept denotes, not its role in constraint application |
| Speed limit | PROPERTY | A quality/quantity inhering in the operational context |
| Speed limiting function | PROCESS | Something that occurs in time (the function executing to limit speed) |
| Machine (vehicle) | STRUCTURE | An entity / physical arrangement |
| Braking performance | PERFORMANCE | A system-level assessed outcome, not an inherent property |

**Cardinality note:** Each concept carries exactly one PSPP dimension in this example. Whether multiple dimensions per concept are allowed is unresolved (see terminology.md, section 3).

## 2. OPB grounding (placeholders — not verified)

| Concept | OPB term | Status |
|---|---|---|
| Speed limit | `[OPB term TBD — requires BioPortal lookup]` | Placeholder; no OPB term asserted |
| Speed limiting function | `[OPB term TBD — requires BioPortal lookup]` | Placeholder; no OPB term asserted |

**Rule:** No OPB class IRI, label, or definition is invented. If a live BioPortal lookup does not return a suitable term, the record states `none` or `out-of-scope` with the lookup recorded as provenance.

## 3. Constraint vs. requirement

| Artifact | Type | Content |
|---|---|---|
| Operating envelope | CONSTRAINT | "Route within geofence Z1; speed ≤ 25 km/h; visibility ≥ 100 m; communications available" |
| Speed limiting requirement | SAFETY_REQUIREMENT | "The speed limiting function shall limit vehicle speed to no more than 25 km/h within geofence Z1" |

**Distinction:** The CONSTRAINT is the linkable artifact that other artifacts depend on. The SAFETY_REQUIREMENT is a stipulated condition that must be satisfied. The constraint may incorporate the requirement's content, but they are different artifacts with different roles.

## 4. Constraint edge direction

```
SAFETY_FUNCTION (speed limiting) → DEPENDS_ON → OPERATING_ENVELOPE_CONSTRAINT
```

**Direction:** Dependent artifact → constraint artifact. The safety function points to the constraint it relies on. The constraint never points to the safety function.

This follows the convention stated in framework.md (section 3.3) and terminology.md (Constraint entry).

## 5. Three semantic operations demonstrated

| Operation | Instance in this example |
|---|---|
| **Graph relation** | `SAFETY_FUNCTION → DEPENDS_ON → OPERATING_ENVELOPE_CONSTRAINT` — an edge between two framework concepts |
| **Annotation** | `opbTerm: [OPB term TBD]` attached to the Speed limit concept — metadata about one concept, not a relationship between two concepts |
| **Correspondence claim** | The operating-envelope CONSTRAINT ↔ ISO 17757 operating-envelope clause — recorded in the mapping layer with provenance, not as a graph edge |

## 6. Correspondence record (multi-axis vocabulary)

| Field | Value |
|---|---|
| Framework concept | OPERATING_ENVELOPE_CONSTRAINT |
| External item | ISO 17757:2019 operating-envelope clause |
| Axis A — Directional relation | `related` (adjacent concept, not verified equivalent) |
| Axis B — Grounding coverage | `partial annotation` (speed sub-concept may be grounded in OPB; envelope as a whole is not) |
| Axis C — Domain classification | `engineering-only` for geofence-policy sub-concept |
| Normative flag | `[FLAGGED — needs verification against published ISO 17757:2019]` |
| Provenance | WCGW `standardChecks.ts`, check `iso17757.safety_function_operating_envelope`; repo path `safety-requirements-god/src/services/standardChecks.ts` |

## 7. What this example does not show

- No verified OPB term (placeholder only)
- No complete correspondence to a verified ISO 17757 clause (normative text not available)
- No machine-checkable validation (RDF/OWL/SHACL — Phase Two/Three matters)
- No safety or compliance claim