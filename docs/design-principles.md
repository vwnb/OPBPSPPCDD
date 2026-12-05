# OPBPSPPCDD — Design Principles

**Phase One draft — for review, not for publication.** Articulates proposed and established principles for OPBPSPPCDD. Each principle carries a status label. Principles marked **[Requires human agreement]** are not settled and must not be treated as adopted.

## Principles

| # | Principle | Statement | Status |
|---|---|---|---|
| 1 | **Physical grounding** | Concepts denoting physical quantities, processes or entities should be grounded in OPB terms verified through BioPortal, with the exact IRI, label, definition and provenance recorded. Where no suitable OPB term is found or verified, record `none` / `out-of-scope` rather than substituting a term. | [Proposed] |
| 2 | **Explicit constraints** | Engineering constraints are first-class, named, linkable artifacts in the knowledge graph, attached to the artifacts that depend on them, with traceability to evidence. Constraint completeness is explicitly "left to review"; a graph link is not evidence of completeness. | [Established in WCGW evidence] |
| 3 | **Semantic traceability** | Every OPB assignment and every correspondence claim carries provenance (source, clause when verified, repo/path reference, lookup date, reviewer). Traceability records what was traced; it does not verify correctness. | [Proposed] |
| 4 | **Reuse of existing ontologies** | Reuse existing ontologies and vocabularies (OPB via BioPortal; others only where evidence supports them) rather than minting new terms. OPB is not redefined, extended, or rewritten. | [Established rule] |
| 5 | **Provenance and evidence** | Mapping records, OPB assignments and correspondence claims include authors, dates, versions and review status; normative standard claims cite verifiable sources. | [Proposed] |
| 6 | **Separation of classification from relations** | PSPP classification (what a concept denotes) is separate from graph relations (how concepts are connected) and from constraint application (what an artifact depends on). | [Established rule] |
| 7 | **Human review** | All OPB term assignments, correspondence types, and envelope-completeness judgements require human review; automation (e.g. keyword heuristics) is a drafting aid, not validation. | [Established in WCGW evidence] |
| 8 | **Avoidance of unsupported equivalence claims** | Semantic equivalence is never claimed from shared terminology alone. Correspondence claims use separate axes (directional semantic relation, grounding coverage, domain classification) rather than a flat enum, and exact correspondence requires verified clause references and verified OPB terms. | [Established rule] |
| 9 | **Explicit edge direction convention** | The direction of dependency links is always from the dependent artifact to the constraint (e.g. `SAFETY_FUNCTION → DEPENDS_ON → OPERATING_ENVELOPE_CONSTRAINT`). The convention is stated explicitly and used consistently; reverse direction is never used for the same semantic meaning. | [Proposed] |
| 10 | **Correspondence type stability** | Correspondence categories are not treated as one interchangeable flat enum. Directional semantic relations (exact / broader / narrower / related) are kept separate from grounding coverage (full / partial / none) and domain classification (engineering-only). | [Proposed] |

## 3. Principles requiring human agreement before Phase Two

The following are explicitly **not yet adopted**; they require human decision:

- Alignment, if any, with BFO, DOLCE, TUpper or UFO (currently acknowledged contextually only; see semantic-foundations.md).
- Whether PSPP classifies relations as well as concepts.
- The correspondence type definitions and thresholds (what counts as "exact" vs "partial").
- Whether MITIGATES/REFINES/DEPENDS_ON/VALIDATES become framework-level relation types or remain WCGW implementation specifics.
- The review process and sign-off criteria for OPB term assignments and correspondence records.

## 4. Non-principles (what OPBPSPPCDD does not adopt)

- No automatic equivalence from shared terminology.
- No redefinition of OPB, ISO 17757:2019, or functional safety.
- No safety, certification or regulatory compliance claim.
- No permanent ontology identifiers minted in Phase One.
