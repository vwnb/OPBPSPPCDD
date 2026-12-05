# OPBPSPPCDD — Worked Semantic Example: Engineering System

**Phase One draft — for review, not for publication.** An end-to-end worked example showing OPBPSPPCDD concepts applied to an engineering-system operating envelope: PSPP classification, OPB grounding (verified via BioPortal search), constraint vs. requirement distinction, constraint edge direction, and a multi-axis correspondence record.

**No OPB terms are invented.** Where an OPB term would be needed, the record shows clearly marked `out-of-scope` status based on actual BioPortal search results.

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

## 2. OPB grounding (verified via BioPortal search — no terms invented)

The following BioPortal searches were performed against ontology `OPB`:

| Search term | Results | Outcome |
|---|---|---|
| `speed` | 0 classes | No OPB class found |
| `visibility` | 0 classes | No OPB class found |
| `motion` | 1 class | `Solid resistive motion process` (OPB:01245) — definition empty; not clearly applicable to autonomous-vehicle speed limiting |

| Concept | OPB term | Status | Basis |
|---|---|---|---|
| Speed limit | none | `out-of-scope` | BioPortal search for "speed" returned 0 classes |
| Visibility minimum | none | `out-of-scope` | BioPortal search for "visibility" returned 0 classes |
| Speed limiting function | none | `out-of-scope` | BioPortal search for "motion" returned `Solid resistive motion process` (OPB:01245) with empty definition; not clearly applicable to this engineering context — requires human review before assertion |

**Observation:** OPB's coverage is heavily weighted toward physics/biophysics domains (distortion, torsion, pressure, chemical kinetic domains, SI units). No OPB class was found for the engineering-relevant concepts "speed" or "visibility". This is an evidence-backed gap, not a reason to substitute a plausible-sounding term.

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
| **Annotation** | `opbTerm: none / out-of-scope` attached to the Speed limit concept — metadata about one concept asserting that no OPB term was found, not a relationship between two concepts |
| **Correspondence claim** | The operating-envelope CONSTRAINT ↔ ISO 17757 operating-envelope clause — recorded in the mapping layer with provenance, not as a graph edge |

## 6. Correspondence record (multi-axis vocabulary)

| Field | Value |
|---|---|
| Framework concept | OPERATING_ENVELOPE_CONSTRAINT |
| External item | ISO 17757:2019 operating-envelope clause |
| Axis A — Directional relation | `related` (adjacent concept, not verified equivalent) |
| Axis B — Grounding coverage | `none / out-of-scope` for all sub-concepts (speed, visibility, geofence policy — no OPB classes found for any) |
| Axis C — Domain classification | `engineering-only` for geofence-policy sub-concept |
| Normative flag | `[FLAGGED — needs verification against published ISO 17757:2019]` |
| Provenance | WCGW standard check `iso17757.safety_function_operating_envelope` (implementation source) |

## 7. What this example does not show

- No verified OPB term (BioPortal searches for speed and visibility returned 0 classes; motion result not applicable)
- No complete correspondence to a verified ISO 17757 clause (normative text not available)
- No machine-checkable validation (RDF/OWL/SHACL — Phase Two/Three matters)
- No safety or compliance claim
