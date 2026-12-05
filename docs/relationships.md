# OPBPSPPCDD — Relationships

**Phase One draft — for review, not for publication.** Describes the conceptual relationships within OPBPSPPCDD and distinguishes five relationship classes that must not be conflated.

## 1. The five relationship classes

| # | Relationship class | What it relates | Nature | Example (evidence-linked) |
|---|---|---|---|---|
| 1 | **PSPP classification** | Concept → PSPP dimension (PROCESS / STRUCTURE / PROPERTY / PERFORMANCE) | Classification field / analytical lens | `Concept.psppDimension` in the WCGW Prisma schema |
| 2 | **Ontological relationships** | Concept → concept, where physical semantics are involved; potentially OPB-grounded | Ontological meaning between entities/processes/properties | OPB term attached as `opbTerm` on a concept denoting a physical quantity |
| 3 | **Engineering constraints and their application** | Dependent artifact → constraint artifact (the artifact that relies on the constraint points to the constraint) | Constraint-driven design link | SAFETY_FUNCTION `DEPENDS_ON` OPERATING_ENVELOPE CONSTRAINT (WCGW ISO 17757 check) |
| 4 | **Evidence and provenance** | Evidence artifact → requirement/function it supports; claim → source | Traceability and attribution | SAFETY_REQUIREMENT linked to verification evidence; SAFETY_FUNCTION linked to validation/proof-test evidence |
| 5 | **External correspondence** | Framework concept/constraint → item of an external vocabulary or standard clause | Mapping-layer assertion with provenance | WCGW operating-envelope encoding ↔ ISO 17757 "autonomous operating envelope" (engineering interpretation, flagged for normative verification) |

## 2. Rules of separation

**Rule A — Do not conflate PSPP classification with graph edge types.**

PSPP (PROCESS / STRUCTURE / PROPERTY / PERFORMANCE) classifies what a concept denotes; it is not a relation type, and a PSPP assignment does not create or explain a graph edge. A concept classified PROPERTY and related by `DEPENDS_ON` to a CONSTRAINT expresses two different things: its aspect (property) and its dependency (constraint application).

**Rule B — Do not assume WCGW implementation relationships are universal framework relationships.**

MITIGATES, REFINES, DEPENDS_ON, VALIDATES and similar labels are observed in the WCGW implementation (standard checks, graph schema). They are implementation relationships used as examples. OPBPSPPCDD does not adopt them as universal relation types; whether any become framework-level relations is unresolved (see terminology.md, unresolved item 5).

**Rule C — Structural graph relationships do not establish semantic completeness or standards compliance.**

The presence of a `DEPENDS_ON` link from SAFETY_FUNCTION to a CONSTRAINT node is a structural traceability hook, not evidence that the constraint captures the full normative operating-envelope requirements of ISO 17757:2019. WCGW's own documentation states envelope completeness is "left to review", and its check is a keyword heuristic on constraint text.

**Rule D — Correspondence is separate from graph edges.**

A correspondence record (external relationship class 5) belongs to a mapping layer with provenance fields (standard, clause when verified, repo/path reference, OPB candidate IRIs or `none`, correspondence type, rationale, confidence/review status, authors, dates). It is not an edge in the engineering graph and does not redefine OPB or the external standard.

**Rule E — Three distinct semantic operations, never conflated.**

The framework distinguishes three different semantic operations that all look like "linking" but are not:

1. **Graph relation** — a labelled edge between two concepts in the engineering graph (e.g. `SAFETY_FUNCTION → DEPENDS_ON → OPERATING_ENVELOPE_CONSTRAINT`). The endpoints are both framework concepts; the edge type is a framework or implementation relation.

2. **Annotation** — an external ontology term (e.g. an OPB IRI) attached as metadata to a single concept or relation (e.g. `opbTerm: http://bhi.washington.edu/OPB#OPB_<n>`). This is not a relationship between two concepts; it is a property-value assertion about one concept.

3. **Correspondence claim** — a provenance-bearing assertion relating a framework concept to an item of an external vocabulary or standard clause (e.g. "this CONSTRAINT is `related` to ISO 17757 clause X"). This lives in the mapping layer, not in the engineering graph.

An OPB term attached as `opbTerm` metadata (operation 2) does not by itself establish a graph relation (operation 1) or a correspondence claim (operation 3). Each operation requires its own provenance and review.

## 3. How the classes interact (worked outline)

For an operating-envelope example:

1. The **operating envelope** is modelled as a CONSTRAINT concept (class 3).
2. A **SAFETY_FUNCTION** is linked to it by `DEPENDS_ON` — direction: **dependent artifact → constraint** (class 3 application; implementation-specific relation).
3. Concepts referenced by the envelope (e.g. speed) may be classified PROPERTY (class 1) and annotated with a verified OPB term (class 2 — annotation, not a graph relation).
4. Verification/validation evidence is linked to the requirement/function (class 4).
5. The relationship between the WCGW encoding and ISO 17757 is recorded as an external correspondence with provenance, flagged for verification against the published standard (class 5 — correspondence claim, not a graph edge).

This outline demonstrates all three semantic operations: graph relation (step 2), annotation (step 3), and correspondence claim (step 5).

## 4. Status

All five classes are proposed for the Phase One specification. The examples are drawn from WCGW implementation evidence and are labelled as such; none is asserted as a universal framework rule pending human agreement.