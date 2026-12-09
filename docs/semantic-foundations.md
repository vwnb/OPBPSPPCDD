# OPBPSPPCDD — Semantic Foundations

**Phase One draft + Phase 3 bridge notes — for review, not for publication.** Explains the relationship of OPBPSPPCDD to existing ontological foundations and vocabularies, and states the rules for recording OPB terms and provenance. OPB remains the preferred external vocabulary for physical-semantics grounding (not foundational to the whole framework); see section 1.

## 1. OPB as an external grounding vocabulary (not foundational to the whole framework)

OPB — the Ontology of Physics for Biology (BioPortal ontology ID `OPB`) — is an **external grounding vocabulary** used to assign physical-semantics meaning to graph concepts. OPB term IRIs are attached to graph concepts/relations as `opbTerm` metadata, indicating which physical quantity, process, or entity a concept denotes.

**Scope of OPB's role.** OPB is **not** foundational to the whole framework. It does not provide the engineering graph's basic structure, does not define concept types (ITEM, HAZARD, SAFETY_FUNCTION, etc.), and does not define relations (MITIGATES, DEPENDS_ON, etc.). CDD and PSPP operate independently of OPB. OPB is foundational only in the narrow sense of being the preferred external source for physical-semantics grounding where such grounding is needed.

**Identifiers and access observed in the workspace evidence:**

| Item | Observed value | Source status |
|---|---|---|
| Ontology | Ontology of Physics for Biology (OPB) | [Sourced] WCGW documentation and service code |
| BioPortal ontology ID | `OPB` | [Sourced] WCGW code queries `https://data.bioontology.org/ontologies/OPB/classes` |
| BioPortal REST API | `https://data.bioontology.org/` (documentation at `https://data.bioontology.org/documentation`) | [Sourced] WCGW documentation; requires server-side `BIOPORTAL_API_KEY` |
| Listing/search endpoints | `/ontologies/OPB/classes` or `/search` with `ontologies=OPB`; returns `prefLabel`, `definition`, `synonym`, `obsolete` | [Sourced] WCGW service code |
| BioPortal class URL pattern | `https://bioportal.bioontology.org/ontologies/OPB?p=classes&conceptid=<encoded IRI>` | [Sourced] WCGW code |
| OPB IRI construction pattern | `http://bhi.washington.edu/OPB#OPB_<n>` (from normalized `OPB:<n>`) | [Sourced] code-observed pattern in `opbDisplayLink`; not an assertion about any particular class |
| Licensing/attribution | Retain source version and attribution; comply with OPB licensing metadata and BioPortal terms; any local copy must come from the official API or authorized OWL/CSV export | [Sourced] WCGW documentation |

**Access check in this session.** BioPortal website (`https://bioportal.bioontology.org/ontologies/OPB`) returned HTTP 403; the BioPortal REST API returned HTTP 401 (unauthorized — requires `BIOPORTAL_API_KEY`). Consequently **no specific OPB class IRI, label or definition was retrieved in this session, and none is asserted anywhere in the framework documents.** Retrieving actual OPB terms (e.g. to ground "speed", "visibility", "motion") is a concrete next step requiring a live BioPortal API key.

**Never invent OPB classes or IRIs.** If no matching OPB term is found or verified, the record states `none` or `out-of-scope` with the lookup recorded as provenance.

## 2. What OPB is not (rules)

- OPB is not an ontology of operating envelopes, geofencing, communications policies, or ISO 17757 conformance (no such correspondence is evidenced).
- OPB is not irrelevant to engineering because it is called the Ontology of Physics for Biology. The name describes scope of content, not a prohibition on engineering use.
- OPB is not redefined, extended, or rewritten by OPBPSPPCDD.
- The absence of a demonstrated OPB mapping in any repository is not proof of incompatibility or irrelevance; it is an absence of demonstrated mapping.

## 3. Other ontological foundations (BFO, DOLCE, TUpper, UFO)

WCGW research documentation (`opbpsppcdd.md`, referenced in the correspondence draft) acknowledges BFO, DOLCE, TUpper and UFO **contextually**, without redefining OPB. The inspected workspace contains:

- no details of any alignment between OPB and BFO/DOLCE/TUpper/UFO,
- no IRIs from those foundations,
- no commitment to adopt any of them.

**Position.** These foundations are recorded as acknowledged contexts, not as adopted foundations. Any alignment of OPBPSPPCDD with BFO, DOLCE, TUpper or UFO requires separate investigation and human agreement; it is deferred beyond Phase One. Nothing in this document concludes that OPB is incompatible with any of them, nor that any of them is required.

## 4. Correspondence vocabulary

Correspondence claims use two separate axes, not one flat enum:

**Axis A — Directional semantic relation** (how the framework concept relates to the external concept):
- **exact** — verified same meaning (requires verified clause references and verified OPB terms);
- **broader** — the external concept is broader (subsumes) the framework concept;
- **narrower** — the external concept is narrower (is subsumed by) the framework concept;
- **related** — adjacent or neighbouring concepts without equivalence.

**Axis B — Grounding coverage** (how much of the framework concept the external term grounds):
- **full annotation** — the external term fully captures the intended meaning of the relevant aspect;
- **partial annotation** — the external term grounds only part of the concept (e.g. a physical quantity referenced by an envelope, but not the envelope as a whole);
- **none / out-of-scope** — no correspondence; explicitly recorded as such with lookup provenance.

**Axis C — Domain classification** (where the concept lives):
- **engineering-only** — meaningful in the engineering implementation but has no external-ontology counterpart.

A correspondence record carries all applicable axes. For example, an operating-envelope CONSTRAINT might be `related` (Axis A) to an ISO 17757 operating-envelope clause, with `partial annotation` (Axis B) for the speed sub-concept grounded in OPB, and `engineering-only` (Axis C) for the geofence-policy sub-concept.

Exact correspondence is never claimed from shared terminology alone. Normative claims about ISO 17757:2019 that rest on repository evidence rather than the published standard text are flagged "[FLAGGED — needs verification against published ISO 17757:2019]".

## 5. Recording rules

For every OPB term used in the framework or its mappings, record:

1. the exact OPB IRI (verified via BioPortal),
2. the label (`prefLabel`) and definition as returned by BioPortal,
3. the BioPortal class URL,
4. the lookup date, reviewer, and access context (API key required),
5. the correspondence type and rationale,
6. the version/attribution/licensing metadata observed for OPB.

Where evidence is insufficient, say so; do not substitute a plausible-sounding term.
