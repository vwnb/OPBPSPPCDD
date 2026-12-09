# OPBPSPPCDD — Conceptual Framework

**Phase One draft + Phase 2/3 bridge-artifact notes — for review, not for publication.** This document defines OPBPSPPCDD as a conceptual framework. The repository now also contains draft RDF/OWL/JSON-LD/SHACL bridge artifacts (`rdf/`, `docs/phase-2-notes.md`, `docs/phase-3-notes.md`), but it is still not a released ontology, not a published/versioned namespace, and not a description of any particular implementation's database schema.

Status: preliminary. No normative claims about ISO 17757:2019 are verified against the published standard text; such claims remain flagged throughout this document.

## 1. Problem it addresses

Engineering knowledge graphs for autonomous and semi-autonomous machine systems — for example, the safety-engineering practice reflected in the ISO 17757:2019-informed workflows observed in the WCGW implementation context — contain concepts such as items, hazards, safety functions, safety requirements, constraints and evidence artifacts. Current practice encodes these as graph nodes and labelled relations, with optional metadata fields for classification and ontology references.

This leaves three gaps:

1. **Physical semantics.** Concepts that denote physical quantities, processes or entities (for example speed, visibility, motion) have no disciplined grounding in an external physical ontology. Grounding, where attempted, is ad hoc and unverified.
2. **Classification discipline.** There is no consistent way to state which aspect of reality a concept denotes — whether it is a process, a structure, a property, or a performance characteristic — independent of how it is connected in the graph.
3. **Constraint explicitness.** Engineering constraints (for example an operating envelope defined by route, zone, speed, visibility and communications conditions) are treated implicitly or as free text, rather than as explicit, linkable, reviewable artifacts with traceability to the artifacts that depend on them.

OPBPSPPCDD addresses these gaps by integrating three components — OPB, PSPP and CDD — with explicit role separation and human review.

## 2. What the framework consists of

The framework consists of the following layers, each a separate reviewable document:

| Layer | Document | Contents |
|---|---|---|
| Framework definition | `docs/framework.md` (this document) | Problem, components, relationships among components, non-claims |
| Terminology | `docs/terminology.md` | Definitions of OPB, PSPP, Process, Structure, Property, Performance, Constraint, Constraint-driven design, Physical semantics, Concept, Relation, Correspondence, Evidence, Provenance; ambiguities and unresolved items |
| Semantic foundations | `docs/semantic-foundations.md` | Relationship of OPB to ontological foundations and external vocabularies; OPB IRI/provenance recording rules; prohibition on inventing classes or IRIs |
| Relationships | `docs/relationships.md` | Five distinct relationship classes and rules against conflation |
| Design principles | `docs/design-principles.md` | Proposed and established principles, each labelled by status |
| Scope and limitations | `docs/scope-and-limitations.md` | What the framework addresses and does not; six explicit distinctions |
| Case studies | `case-studies/` | Openly publishable examples only; see `docs/case-study-recommendation.md` |
| Worked example (engineering system) | `docs/worked-example-engineering-system.md` | End-to-end demonstration: PSPP classification, OPB grounding placeholder, constraint vs. requirement, edge direction, multi-axis correspondence |
| Worked example (agent observability) | `docs/worked-example-agent-observability.md` | Agent constraint observability: observation channel, violation timing, PSPP as agent–artifact links, multi-axis correspondence to public WCGW field note |
| Worked example (medical device) | `docs/worked-example-medical-bridge.md` | ISO 14971 hazard/hazardous-situation/harm chain: PSPP classification, verified OPB candidates (mostly unsuitable), stored risk estimates, CDD constraint-edge gap, multi-axis correspondence with an exact permutation test of the OPB×PSPP table |
| Phase 2 notes | `docs/phase-2-notes.md` | Bridge vocabulary decisions (annotation-only); historical Phase 2 record with Phase 3 supersession notes |
| Phase 3 notes | `docs/phase-3-notes.md` | OWL/SHACL bridge evolution and 3-tier OPB integration model |
| RDF/validation artifacts | `rdf/`, `scripts/validate_phase2.py` | Draft Turtle/JSON-LD/SHACL artifacts and validation script (not a released ontology) |

## 3. The components: OPB, PSPP, CDD

### 3.1 OPB — Ontology of Physics for Biology

**What it is.** OPB is the Ontology of Physics for Biology, registered in NCBO BioPortal under ontology ID `OPB`. It contains physics and biophysics-leaning terms (physical entities, processes, properties, quantities). In the WCGW implementation context it is accessed at runtime through the NCBO BioPortal REST API (`https://data.bioontology.org`), which requires a server-side `BIOPORTAL_API_KEY`; OPB is not mirrored into a local database, and no local OPB OWL dump is present in the inspected workspace.

**What it contributes.** OPB is the **preferred external vocabulary for grounding the physical-semantics dimension** of concepts. OPB term IRIs may be attached to graph concepts and relations as metadata (`opbTerm`) alongside a PSPP dimension, indicating which physical quantity, process, or entity a concept denotes. In WCGW's own words: "OPB gives us words for the physics."

**Scope of OPB's role.** OPB is **not** foundational to the whole framework. It does not provide the engineering graph's basic structure, does not define concept types (ITEM, HAZARD, SAFETY_FUNCTION, etc.), and does not define relations (MITIGATES, DEPENDS_ON, etc.). CDD and PSPP operate independently of OPB. OPB is foundational only in the narrow sense of being the preferred external source for physical-semantics grounding where such grounding is needed.

**Boundaries (evidence-backed).**

- OPB does **not** define safety categories, operating envelopes, geofencing policies, communications availability, or ISO 17757 conformance.
- The inspected repository contains **no curated OPB-to-ISO 17757 crosswalk** and no enumeration of OPB classes suitable for any specific engineering concept.
- Specific OPB class IRIs, labels and definitions must be retrieved from BioPortal and verified by a human; **none are asserted in this framework document.**
- The IRI construction `http://bhi.washington.edu/OPB#OPB_<n>` is observed in WCGW source code (`opbDisplayLink`) as the link pattern used for BioPortal class URLs. It is a code-observed pattern, not an assertion about any particular OPB class.

**Important.** OPB is not irrelevant to engineering because it is called the Ontology of Physics for Biology. The absence of a demonstrated mapping in any repository is **not** proof of incompatibility or irrelevance; it is simply an absence of demonstrated mapping.

### 3.2 PSPP — Process / Structure / Property / Performance

**What it is.** A four-dimension classification scheme (enum values: PROCESS, STRUCTURE, PROPERTY, PERFORMANCE) applied to concepts as a classification field (in WCGW: `Concept.psppDimension`).

**What it contributes.** An analytical lens that answers "which aspect of reality does this concept denote?" — a process occurring in time, a structure or entity, a property or quantity, or a performance characteristic. PSPP helps structure knowledge independently of graph connectivity.

**Boundary.** PSPP is a **classification**, not a graph edge type. It does not by itself establish semantic equivalence, ontological meaning, or correspondence to any external standard.

### 3.3 CDD — Constraint-driven design

**What it is.** The principle that engineering constraints are explicit, named, linkable artifacts in the knowledge graph, attached to the artifacts that depend on them, with traceability to evidence.

**Edge direction convention.** The direction of the dependency link is always **from the dependent artifact to the constraint**: the artifact that relies on the constraint points to the constraint it depends on. For example, `SAFETY_FUNCTION → DEPENDS_ON → OPERATING_ENVELOPE_CONSTRAINT`. A constraint never points to the things that depend on it. This convention is used consistently throughout the framework.

**What it contributes.** A representational pattern in which, for example, an operating envelope (route, zone, speed, visibility, communications conditions) is modelled as a CONSTRAINT artifact, and a dependent artifact such as a SAFETY_FUNCTION is linked to it (in WCGW practice, via relation type `DEPENDS_ON`), so that every safety function can be shown to name the operating envelope it relies on. Constraints, evidence links and review status are first-class; completeness of any envelope remains "left to review" (WCGW documentation wording).

## 4. How the components work together

Conceptually, treatment of any graph concept proceeds as follows:

1. **Classify** the concept with a PSPP dimension (Process / Structure / Property / Performance).
2. **Ground** physical aspects: if the concept denotes a physical aspect, look up a candidate OPB term through BioPortal (search workflow, copy the exact IRI, no fabrication) and record it as `opbTerm` metadata with provenance (source, lookup date, reviewer).
3. **Constrain** explicitly: model engineering constraints as first-class CONSTRAINT artifacts; link dependent artifacts to them (e.g. SAFETY_FUNCTION → CONSTRAINT); trace requirements and functions to verification and validation evidence.
4. **Correspond** separately: record any correspondence to external standards or vocabularies (e.g. ISO 17757) in a separate mapping layer with provenance fields, never by redefining OPB or the standard.

**Role separation.** OPB does not classify by PSPP dimension; PSPP does not assert ontological meaning; CDD does not depend on OPB, and OPB does not depend on PSPP or CDD. Integration is by analyst assignment plus human review — never by automatic equivalence from shared terminology alone.

## 5. What the framework does not claim to do

- It does **not** redefine OPB, functional safety, or ISO 17757:2019.
- It does **not** certify or attest safety, functional safety, or regulatory compliance.
- It is **not** a description of WCGW's database schema or implementation. WCGW is an implementation and research context, not the authority defining the framework.
- It does **not** assert semantic equivalence between OPB classes and ISO 17757 concepts based on shared terminology alone.
- It does **not** provide complete/verified OPB term coverage, a released/published ontology namespace, or production SPARQL/SHACL deployment profiles. Draft OWL/RDF/JSON-LD/SHACL bridge artifacts exist for review, but they use placeholder IRIs and contain no real OPB class assertions.
- It does **not** prove that any operating envelope is complete for any site.

## 6. Status

Phase One conceptual draft plus draft Phase 2/3 bridge artifacts. Awaiting human review and approval before any publication. Phase 2 was treated as a future machine-readable step in early drafts; Phase 2/3 artifacts now exist as review drafts (not a released ontology). Normative statements about ISO 17757:2019 that rest on repository evidence rather than the published standard text are flagged "[FLAGGED — needs verification against published ISO 17757:2019]" throughout the Phase One documents.

