# OPBPSPPCDD — Worked Semantic Example: Medical-Device Hazard Chain (ISO 14971)

**Phase One draft — for review, not for publication.** A third worked example applying OPBPSPPCDD to a generic closed-loop medical-device pattern: PSPP classification, OPB grounding verified through BioPortal, an ISO 14971 hazard / hazardous situation / harm chain, risk estimates, control measures and tests, constraint-driven-design edge analysis, and a multi-axis correspondence record.

**Source.** WCGW project `OVB_MEDICAL_BRIDGE` (`cmxaz96020000l408itr2ty4u`), work item `OVB-MED-01` (`cmxazb2sl0004l408rnuo8c85`), read through the WCGW MCP on 2026-12-05. The project is a draft research pattern (`status: draft`), explicitly "a generic pattern, not a specific device", and does not claim to be a validated safety case. This document records what that project contains; it does not amend it.

**No OPB terms are invented.** Every OPB IRI, label and definition below was retrieved from NCBO BioPortal (ontology `OPB`) on 2026-12-05. Where a term does not fit, the record says so rather than substituting a plausible-sounding class.

**No safety, functional-safety or regulatory-compliance claim is made.** ISO 14971 clause references are kept general and are flagged as unverified against the published standard text.

## Scenario

A closed-loop ventilator adjusts airway pressure and gas flow using a patient model (compliance, resistance, respiratory effort). The controller cannot reliably distinguish values it measured from values it inferred, remembered, or received late; its own consistency check can confirm a false belief — for example, a drifting pressure sensor validated against the same patient model it feeds. The pattern’s question is what must be true for the controller’s belief about lung state to remain tied to a current measurement.

## 1. Concepts and PSPP classification

The work item contains 14 concepts: one item, one hazard, two hazardous situations, two harms, one constraint, three risk-control measures, one benefit-risk analysis and three test cases.

| Key | WCGW type | PSPP dimension | OPB annotation |
|---|---|---|---|
| `VENT_ITEM` | ITEM | STRUCTURE | `OPB_01741` |
| `VENT_HAZ_BELIEVED_COMPLIANCE` | HAZARD | PROPERTY | `OPB_00011` |
| `VENT_HS_OVERPRESSURE` | HAZARDOUS_SITUATION | PROPERTY | `OPB_00509` |
| `VENT_HS_UNDERVENT` | HAZARDOUS_SITUATION | PERFORMANCE | `OPB_00154` |
| `VENT_HARM_BAROTRAUMA` | HARM | PERFORMANCE | `OPB_01534` |
| `VENT_HARM_HYPOXIA` | HARM | PERFORMANCE | `OPB_00299` |
| `VENT_CON_NO_INFERRED_AS_MEASURED` | CONSTRAINT | PROPERTY | `OPB_00154` |
| `VENT_RCM_INDEPENDENT_LIMIT` | RISK_CONTROL_MEASURE | STRUCTURE | `OPB_00509` |
| `VENT_RCM_PROVENANCE_TAGS` | RISK_CONTROL_MEASURE | PROCESS | `OPB_00299` |
| `VENT_RCM_NO_SELF_CONFIRM` | RISK_CONTROL_MEASURE | STRUCTURE | `OPB_00299` |
| `VENT_BRA_UNDERVENT` | BENEFIT_RISK_ANALYSIS | (none) | (none) |
| `VENT_TC_PROVENANCE` | TEST_CASE | (none) | (none) |
| `VENT_TC_LIMITER` | TEST_CASE | (none) | (none) |
| `VENT_TC_CROSSCHECK` | TEST_CASE | (none) | (none) |

**Classification observations for review:**

- `VENT_HAZ_BELIEVED_COMPLIANCE` is classified PROPERTY. A hazard is a potential source of harm, not obviously a property or quantity; the classification may be describing the *believed state* rather than the hazard.
- The hazardous situations carry PSPP dimensions (PROPERTY, PERFORMANCE) even though a situation is an occurrence or state of affairs; whether PSPP is meant to classify situations at all is unresolved in the framework.
- The constraint is classified PROPERTY. The first worked example leaves constraint artifacts unclassified on the rationale that PSPP classifies what a concept denotes, not its role in constraint application. The two examples therefore use different conventions.
- Test cases and the benefit-risk analysis carry no PSPP dimension; the framework does not yet say whether artifact-only concepts require one.

**Cardinality note:** Each concept carries at most one PSPP dimension here. Whether multiple dimensions per concept are allowed remains unresolved (terminology.md, section 3).

## 2. OPB grounding (verified via BioPortal — no terms invented)

The project annotates ten concepts with six distinct OPB classes. All six were retrieved live from BioPortal on 2026-12-05.

| IRI | Label | Definition (as returned) |
|---|---|---|
| `OPB_00509` | Fluid pressure | "A momentum driving force that is the force per unit area that a fluid exerts on itself or on a surface that bounds the fluid, and can accelerate or displace a portion of fluid" |
| `OPB_00299` | Fluid flow rate | "A flow rate property that is the temporal derivative of a fluid volume" |
| `OPB_00154` | Fluid volume | "An amount property that is the temporal integral of an fluid flow rate relative to an initial volume" (wording as returned) |
| `OPB_00011` | Fluid conductance | (no definition returned) |
| `OPB_01534` | Potential energy flow rate | "Energy flow rate that is the temporal rate of the transfer of potential energy from one dynamical entity to another" |
| `OPB_01741` | Thermodynamic flow | "A physics occurrent that is the flow of energy or entropy" |

**Independent cross-check against the OPB OWL.** The labels above were additionally checked against the published OPB ontology file (`opb.owl`, `xml:base="http://bhi.washington.edu/OPB"`): all six labels match exactly, and five of the six carry an `rdfs:comment` definition. `OPB_00011` has no `rdfs:comment` in the OWL either, which corroborates the "no definition returned" note below as a property of the ontology rather than a retrieval failure. This cross-check is corroboration of the labels and definitions, not a second live BioPortal retrieval.

**Suitability assessment.** An attached `opbTerm` is an annotation (relationships.md, Rule E, operation 2), not proof that the concept *is* the OPB class. The table below records a candidate reading only; none is accepted, and each requires human review.

| Concept | Candidate | Assessment | Reasoning |
|---|---|---|---|
| `VENT_HS_OVERPRESSURE` | Fluid pressure (`OPB_00509`) | Partial — plausible physical quantity | Overpressure involves airway pressure above the intended level, so a pressure class is relevant; the situation itself is not a quantity. |
| `VENT_HS_UNDERVENT` | Fluid volume (`OPB_00154`) | Partial — plausible physical quantity | Underventilation bears on delivered tidal/minute volume; the situation is not itself a volume. |
| `VENT_RCM_INDEPENDENT_LIMIT` | Fluid pressure (`OPB_00509`) | Partial — quantity acted on | An independent pressure limiter relates to pressure, but the artifact is a control measure, not the pressure. |
| `VENT_HARM_HYPOXIA` | Fluid flow rate (`OPB_00299`) | Unsuitable | Hypoxia is a physiological injury; flow rate may be causal but is not what the harm denotes. |
| `VENT_HARM_BAROTRAUMA` | Potential energy flow rate (`OPB_01534`) | Unsuitable | Barotrauma is tissue injury; it is not an energy flow rate. |
| `VENT_CON_NO_INFERRED_AS_MEASURED` | Fluid volume (`OPB_00154`) | Unsuitable | The constraint is a normative/epistemic rule about provenance, not a physical volume. |
| `VENT_RCM_PROVENANCE_TAGS` | Fluid flow rate (`OPB_00299`) | Unsuitable | Provenance tagging is informational, not a physical flow. |
| `VENT_RCM_NO_SELF_CONFIRM` | Fluid flow rate (`OPB_00299`) | Unsuitable | The requirement is about evidential independence, not flow. |
| `VENT_HAZ_BELIEVED_COMPLIANCE` | Fluid conductance (`OPB_00011`) | Unsuitable | The hazard is an epistemic/control condition; conductance is a physical property. The OPB class also has no returned definition, so only its label is verified. |
| `VENT_ITEM` | Thermodynamic flow (`OPB_01741`) | Unsuitable | The ventilator is a structure/artifact, not a flow process. |

**Result:** three annotations are partial at best and seven are unsuitable as stated; none is accepted. The pattern appears to use OPB as a vocabulary for the *physical quantities involved* while attaching terms to artifacts that are not those quantities. If OPB grounding is wanted, it belongs on a physical sub-concept (for example, an airway-pressure quantity) rather than on the hazard, harm, constraint or control-measure artifact itself. This is an assessment for human review, not a finding that the project is wrong.

**Coverage gap:** `OPB_00011` returned a label but no definition from BioPortal. Label-only verification is weaker than definition-level verification and is recorded as such.

## 3. ISO 14971 hazard chain and risk estimates

The graph encodes one hazard leading to two hazardous situations, each leading to a harm:

```
VENT_HAZ_BELIEVED_COMPLIANCE
  LEADS_TO VENT_HS_OVERPRESSURE  LEADS_TO VENT_HARM_BAROTRAUMA
  LEADS_TO VENT_HS_UNDERVENT     LEADS_TO VENT_HARM_HYPOXIA
```

Read in ISO 14971 terms, the hazard is the controller acting on a believed lung state not backed by a current measurement; the hazardous situations are overpressure and underventilation; the harms are barotrauma and hypoxia/hypercapnia. Exact clause numbers for hazard identification, risk estimation, risk control and residual-risk evaluation are **not verified here** and are `[FLAGGED — needs verification against published ISO 14971:2019]`.

**Risk acceptability policy in the work item** (as stored):

| Severity (1–5) | Label | Unacceptable from probability level |
|---|---|---|
| 1 | Negligible | never (null) |
| 2 | Minor | 5 (Frequent) |
| 3 | Serious | 4 (Probable) |
| 4 | Critical | 3 (Occasional) |
| 5 | Catastrophic | 2 (Remote) |

Probability levels: 1 Improbable, 2 Remote, 3 Occasional, 4 Probable, 5 Frequent.

**Stored estimates:**

| Hazardous situation | Initial severity / probability | Initial acceptable? | Residual severity / probability | Residual acceptable? |
|---|---|---|---|---|
| `VENT_HS_OVERPRESSURE` | Critical (4) / Occasional (3) | No | Critical (4) / Remote (2) | Yes |
| `VENT_HS_UNDERVENT` | Catastrophic (5) / Probable (4) | No | Catastrophic (5) / Occasional (3) | No |

The underventilation residual risk remains unacceptable under the work item’s own policy. That is a statement about the stored graph, not a conclusion about any real device.

## 4. Benefit-risk analysis

`VENT_BRA_UNDERVENT` exists as a benefit-risk analysis artifact with no PSPP dimension. The graph records no human acceptance of it, and its text is not reproduced here. Under ISO 14971 a benefit-risk determination is a reviewed judgment, so the artifact’s presence must not be read as an approved determination; the relevant clause reference is `[FLAGGED — needs verification against published ISO 14971:2019]`.

## 5. Control measures and tests

| Artifact | Type | PSPP | Mitigates (observed) |
|---|---|---|---|
| `VENT_RCM_INDEPENDENT_LIMIT` | RISK_CONTROL_MEASURE | STRUCTURE | hazardous-situation layer |
| `VENT_RCM_PROVENANCE_TAGS` | RISK_CONTROL_MEASURE | PROCESS | hazardous-situation layer |
| `VENT_RCM_NO_SELF_CONFIRM` | RISK_CONTROL_MEASURE | STRUCTURE | hazardous-situation layer |
| `VENT_CON_NO_INFERRED_AS_MEASURED` | CONSTRAINT | PROPERTY | hazard layer |

Three test cases are connected by `VALIDATES` edges to control measures: `VENT_TC_PROVENANCE`, `VENT_TC_LIMITER`, `VENT_TC_CROSSCHECK`. The graph records no execution result for any of them, so verification is planned, not demonstrated.

The project contains five `MITIGATES` edges in total: the three control measures and the constraint mitigate the hazard/hazardous-situation layer. The exact source–target pairing is read from the graph rather than assumed here.

## 6. Constraint-driven-design analysis

The framework’s CDD convention is that a dependent artifact points to the constraint it relies on: `dependent artifact → DEPENDS_ON → constraint`, and a constraint never points to its dependents (framework.md, section 3.3; relationships.md, class 3).

Observed in `OVB_MED-01`:

1. `VENT_CON_NO_INFERRED_AS_MEASURED` exists as a named, linkable constraint. That satisfies the “explicit, named artifact” part of CDD.
2. No artifact in the graph points to that constraint with `DEPENDS_ON`. The application link that CDD requires is absent.
3. The constraint is instead a *source* of a `MITIGATES` edge toward the hazard. That treats the constraint artifact like a control measure, conflating two roles the framework keeps separate: constraint application (class 3) and mitigation/evidence (class 4).
4. The constraint is classified PSPP PROPERTY, although constraint artifacts are conventionally left unclassified in the engineering-system example.

**Assessment for review:** the constraint is present but not applied in the CDD sense. A dependent artifact — for example a controller function, an alarm function, or `VENT_RCM_NO_SELF_CONFIRM` — should carry the `DEPENDS_ON` edge to `VENT_CON_NO_INFERRED_AS_MEASURED`, while the constraint itself should not stand in as a mitigator. Whether the constraint is also a control measure is a separate modeling decision that should be stated explicitly. This is reported as a traceability gap, not as proof that the device design is unsafe.

## 7. Three semantic operations demonstrated

| Operation | Instance in this example |
|---|---|
| **Graph relation** | `VENT_HAZ_BELIEVED_COMPLIANCE → LEADS_TO → VENT_HS_UNDERVENT → LEADS_TO → VENT_HARM_HYPOXIA`; and the missing intended `dependent artifact → DEPENDS_ON → VENT_CON_NO_INFERRED_AS_MEASURED` |
| **Annotation** | `opbTerm` values attached to individual concepts (for example `OPB_00509` on `VENT_HS_OVERPRESSURE`), recorded as metadata with BioPortal provenance |
| **Correspondence claim** | The graph’s ISO 14971 framing — hazard / hazardous situation / harm / risk control — recorded in the mapping layer with flagged clause references, not as a graph edge |

## 8. Correspondence record (multi-axis vocabulary)

| Field | Value |
|---|---|
| Framework concept | Hazard–hazardous-situation–harm chain with risk-control measures and a constraint |
| External item | ISO 14971:2019 risk-management process |
| Axis A — Directional relation | `related` (the graph follows the ISO 14971 shape; not a verified equivalence or clause-by-clause mapping) |
| Axis B — Grounding coverage | `partial / candidate` — ten concepts carry OPB annotations, but three are partial at best, seven are unsuitable as stated, and one OPB class lacks a definition; no annotation is accepted |
| Axis C — Domain classification | `engineering-only` for the provenance, alarm and controller concepts; ISO 14971 clause references `[FLAGGED — needs verification against published ISO 14971:2019]` |
| Normative flag | `[FLAGGED — needs verification against published ISO 14971:2019]` |
| Provenance | WCGW project `OVB_MEDICAL_BRIDGE`, work item `OVB-MED-01`, read 2026-12-05; OPB labels/definitions from NCBO BioPortal, retrieved 2026-12-05 |

### 8.1 Table-level test of the correspondence

Axis B records that OPB grounding is partial and mostly unsuitable. A natural next question is whether the *pattern* of OPB assignment nonetheless lines up with the PSPP classification — i.e. whether concepts that share a PSPP dimension tend to share an OPB class. For the ten annotated concepts this is a 6×4 contingency table (six OPB classes × four PSPP dimensions) and can be tested directly.

| Statistic | Value |
|---|---|
| χ² (df = 15) | 12.2222 |
| Cramér's V | 0.6383 |
| H(OPB) | 1.6957 nats |
| H(PSPP) | 1.3138 nats |
| Mutual information (MI) | 0.7070 nats |
| MI / √(H(OPB)·H(PSPP)) | 0.4737 |
| MI / min(H(OPB), H(PSPP)) | 0.5381 |

A Cramér's V of 0.64 looks like a moderate association, but with n = 10 and df = 15 it is not evidence of one. Enumerating all **16,800** margin-preserving relabelings of the OPB classes (`10! / (3!3!3!1!)`) gives an exact null:

| Quantity | Null min | Null mean | Null max | Observed | p(≥ obs) |
|---|---|---|---|---|---|
| MI (nats) | 0.7070 | 0.8435 | 1.3138 | 0.7070 | 1.0000 |
| χ² | 12.2222 | 16.6667 | 30.0000 | 12.2222 | 1.0000 |

The observed labeling is the **minimum-MI / minimum-χ² arrangement** among all relabelings that keep the margins fixed. In words: the OPB classes are assigned to PSPP dimensions *as independently as the margins allow*, not more. `p(MI ≥ obs) = 1.0000` rules out a positive association; `p(MI ≤ obs) = 0.3000` (5,040 of 16,800 labelings) also rules out a significant anti-association. Neither direction is supported.

Three cautions follow:

- **The non-zero MI is forced by the margins, not earned by correspondence.** OPB block sizes are `1, 1, 1, 2, 2, 3` and PSPP margins are `3, 3, 3, 1`; a dimension present on only one concept (PROCESS) must still land somewhere, so a zero MI is not attainable without changing the data.
- **The apparent NMI of 0.47 is a zero-baseline artifact.** The rule-of-thumb null MI, `(r−1)(c−1)/(2n) = 15/20 = 0.75`, is close to the enumerated null mean of 0.84; normalising against zero rather than against that baseline overstates the signal.
- **The corresponding tidy claim is wrong.** It would be tempting to say "a PSPP coarsening of OPB gives MI = 0". It does not: coarsening to a single PSPP dimension gives `MI = H(PSPP) = 1.3138`, which is the null *maximum*, not zero.

This is a record of a test for review, not a claim that OPB and PSPP are unrelated in general. It says that *this* ten-concept assignment carries no association detectable at its sample size, and that Cramér's V must not be quoted here as evidence that the vocabularies align.

## 9. What this example shows

- A real WCGW medical-device pattern can be read through OPBPSPPCDD without changing the project.
- PSPP, OPB annotation, CDD application, evidence and external correspondence are separable: the graph contains all five kinds of statement, and the example keeps them distinct.
- OPB can supply verified labels and definitions for the physical quantities around a hazard chain (pressure, flow, volume, energy flow, thermodynamic flow).
- The CDD edge convention gives a concrete, checkable question: does any dependent artifact point to the constraint? Here, none does.
- A structural graph-completeness score can be high while content-level questions remain open; completeness is not correctness.
- A correspondence claim can be tested at the table level and rejected: here an exact permutation test finds the OPB×PSPP assignment no more associated than chance, so Cramér's V is not evidence of alignment.

## 10. What this example does not show

- No verified ISO 14971 clause mapping; all clause references are flagged.
- No validated OPB grounding; every annotation is a candidate, and most are unsuitable as attached.
- No executed tests and no demonstrated verification.
- No human acceptance of the benefit-risk analysis.
- No machine-checkable validation (RDF/OWL/SHACL — Phase Two/Three matters).
- No safety, functional-safety or compliance claim about any ventilator or device.
- No modification of the WCGW project; the graph is described as found.

## 11. Findings for human review

| # | Finding | Evidence | Proposed action |
|---|---|---|---|
| 1 | OPB annotations mostly do not fit the concepts they are attached to | Seven of ten unsuitable; three partial at best (section 2) | Move OPB grounding to physical sub-concepts (pressure, flow, volume) or mark `out-of-scope`; do not treat annotation as definition |
| 2 | `OPB_00011` (Fluid conductance) has no BioPortal definition | Live lookup returned an empty definition list | Treat as label-only; find a defined class before relying on it |
| 3 | Hazard classified PROPERTY | `VENT_HAZ_BELIEVED_COMPLIANCE` PSPP = PROPERTY | Review whether the hazard or the believed state is being classified |
| 4 | Hazardous situations classified as PROPERTY / PERFORMANCE | Both hazardous-situation concepts carry PSPP dimensions | Decide whether PSPP applies to situations at all; record the convention |
| 5 | Constraint classified PROPERTY, unlike the engineering-system example | `VENT_CON_NO_INFERRED_AS_MEASURED` PSPP = PROPERTY | Apply one convention for constraint artifacts across examples |
| 6 | CDD application edge missing | No `DEPENDS_ON` targets the constraint; constraint is a `MITIGATES` source | Add `dependent artifact → DEPENDS_ON → constraint`; separate constraint role from control-measure role |
| 7 | Structural completeness reported as 1.0 | `wcgw_get_graph_completeness` result | Treat the score as link coverage only, not content validity |
| 8 | Tests unexecuted; benefit-risk analysis unaccepted | Three `VALIDATES` edges, no results; `VENT_BRA_UNDERVENT` with no acceptance | Record execution evidence and human acceptance before any claim |
| 9 | One concept is orphaned | 13 of 14 concepts connected | Identify the orphan and either link or justify it |
| 10 | Underventilation residual risk remains unacceptable under the project’s own policy | Residual Catastrophic (5) / Occasional (3) | Review whether further risk control or a benefit-risk determination is required |
| 11 | OPB assignment shows no association with PSPP beyond chance | 6×4 table, MI 0.7070 nats; exact permutation: observed MI is the null minimum, `p(MI ≥ obs) = 1.0000` (section 8.1) | Do not cite Cramér's V (0.64) as alignment evidence; treat OPB and PSPP as independent axes at this sample size |

## Relationship to the other worked examples

| Dimension | Engineering-system example | Agent observability example | Medical-device example |
|---|---|---|---|
| Primary artifact | Operating-envelope CONSTRAINT | Agent design constraint with observation channel | Hazard → hazardous situation → harm chain with constraint and control measures |
| PSPP role | Classifies physical aspects (speed = PROPERTY, etc.) | Links agent to safety artifacts | Classifies graph concepts unevenly; several assignments questionable |
| OPB role | Placeholder; no terms found | Physical terms traversed by agent; none asserted | Ten annotations, six verified classes; most are candidates, not accepted |
| Edge direction | Dependent → constraint | Constraint → observation channel → violation timing | Intended dependent → constraint is missing; constraint is a MITIGATES source |
| Correspondence | ISO 17757 (preliminary, flagged) | WCGW public field note (related, not equivalent) | ISO 14971 (related, clause references flagged) |

## Provenance and non-claims

- WCGW project `OVB_MEDICAL_BRIDGE` (`cmxaz96020000l408itr2ty4u`), work item `OVB-MED-01` (`cmxazb2sl0004l408rnuo8c85`), concept graph and completeness checks read through the WCGW MCP on 2026-12-05. The project was not modified.
- OPB classes `OPB_00509`, `OPB_00299`, `OPB_00154`, `OPB_00011`, `OPB_01534`, `OPB_01741` retrieved from NCBO BioPortal, ontology `OPB`, on 2026-12-05. Labels and definitions are quoted as returned, including returned grammar.
- This is a Phase One review document. It is not a safety case, not a risk-management file, not a certification artifact, and not a substitute for review by a qualified medical-device safety engineer.
