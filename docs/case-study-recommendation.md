# OPBPSPPCDD — Case-Study Recommendation

**Phase One draft — for review, not for publication.** Assesses the three candidate case studies against the open-source requirement and recommends which belong in the first public specification.

## Open-source requirement (applied to all candidates)

Every example, dataset, mapping and supporting artifact must be suitable for public redistribution under its applicable licence, with attribution preserved. Excluded: private client/partner information, confidential architecture, private datasets, unpublished research, non-redistributable agent traces, credentials/secrets/personal information, copyrighted material without permission. Where required information is unavailable or non-redistributable, exclude the case study or replace it with a clearly labelled synthetic example.

## Candidate A — engineering-system demonstration

**Evidence in this workspace.** None for this candidate. The inspected workspace contains the Phase One specification documents; the OPB↔ISO 17757 correspondence evidence has been absorbed into them. No files, datasets, architecture descriptions, safety cases, or validation results are present for this candidate.

**Consequence.** No documented facts about physical entities, processes, vehicle/environmental properties, operating conditions, constraints, safety functions or traceability can be included. Nothing about this candidate may be invented (no architecture, no safety functions, no validation results).

**Recommendation.** Exclude from the first public specification unless publicly accessible, appropriately licensed material is located and reviewed. If an engineering-system demonstration is desired before such material exists, use a clearly labelled synthetic example stating precisely what is fabricated and why — or omit the demonstration entirely. Do not force this case study into the specification to fill a directory.

## Candidate B — agent and knowledge-traceability demonstration

**Evidence in this workspace.** None. No agent traces, knowledge-graph demonstrations, or related material are present in the inspected workspace.

**Consequence.** No demonstration of physical knowledge grounding, PSPP classification, constraint representation, knowledge traversal or agent–knowledge-graph relationships can be sourced. Private agent traces and proprietary research material must not be used.

**Recommendation.** Exclude from the first public specification unless an openly publishable, independently inspectable demonstration is identified and cleared for redistribution. A synthetic, clearly labelled trace is permissible only if every element is marked synthetic and no proprietary material is used.

## Candidate C — ISO 17757:2019 (standards-correspondence investigation)

**Evidence in this workspace.** The OPB↔ISO 17757 correspondence evidence (previously `opb-iso17757-correspondence.md`, now absorbed into the Phase One documents) is the starting point for this candidate. It is evidence-backed, states its scope up front, and preserves the central distinction: this is a semantic correspondence exercise, not a redefinition of OPB or ISO 17757.

**Limitations already recorded in the draft.** The normative text of ISO 17757:2019 is not present in the inspected repository; normative claims are flagged for verification; no OPB class correspondences are asserted; the operating-envelope trace (check `iso17757.safety_function_operating_envelope`) demonstrates structural traceability, not semantic completeness or standards compliance.

**Recommendation.** Include Candidate C in the first public specification as the **standards-correspondence investigation**, with the following conditions:

1. Publish the existing correspondence draft unchanged except for review-driven corrections; preserve all evidence citations, flags, and limitations.
2. Keep every normative statement flagged "[FLAGGED — needs verification against published ISO 17757:2019]" until verified against the published standard.
3. Do not reproduce copyrighted ISO text.
4. Do not add new case-study directories without public, licensed material.
5. Add this recommendation document itself as part of the specification front matter.

## Recommended case-study set for Phase One

| Purpose | Case study | Status |
|---|---|---|
| Engineering-system demonstration | (name withheld — no public licensed material) | **Excluded** (no public evidence in workspace; synthetic only if later justified) |
| Agent and knowledge-traceability demonstration | (name withheld — no public licensed material) | **Excluded** (no public evidence in workspace; synthetic only if later justified) |
| Standards-correspondence investigation | ISO 17757:2019 | **Included — preliminary** (existing correspondence draft; all normative claims flagged) |

**Directory implication.** Do not create case-study directories for excluded candidates unless and until public, licensed material exists. If created later, each must contain its own licensing and attribution information.