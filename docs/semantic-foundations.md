# OPBPSPPCDD — Semantic Foundations

**Phase One draft — for review, not for publication.** Explains the relationship of OPBPSPPCDD to existing ontological foundations and vocabularies, and states the rules for recording OPB terms and provenance. OPB is preserved as a foundational component of the framework.

## 1. OPB as a foundational component (preserved)

OPB — the Ontology of Physics for Biology (BioPortal ontology ID `OPB`) — is a foundational component of OPBPSPPCDD in the sense of *physical-semantics grounding*: it is the external source from which candidate physical term IRIs are drawn and attached to graph concepts/relations as `opbTerm` metadata.

**Identifiers and access observed in the workspace evidence:**

| Item | Observed value | Source status |
|---|---|---|
| Ontology | Ontology of Physics for Biology (OPB) | [Sourced] WCGW docs/opb.md and service code |
| BioPortal ontology ID | `OPB` | [Sourced] WCGW code queries `https://data.bioontology.org/ontologies/OPB/classes` |
| BioPortal REST API | `https://data.bioontology.org/` (documentation at `https://data.bioontology.org/documentation`) | [Sourced] WCGW docs/opb.md; requires server-side `BIOPORTAL_API_KEY` |
| Listing/search endpoints | `/ontologies/OPB/classes` or `/search` with `ontologies=OPB`; returns `prefLabel`, `definition`, `synonym`, `obsolete` | [Sourced] WCGW `src/services/opb.ts` |
| BioPortal class URL pattern | `https://bioportal.bioontology.org/ontologies/OPB?p=classes&conceptid=<encoded IRI>` | [Sourced] WCGW code |
| OPB IRI construction pattern | `http://bhi.washington.edu/OPB#OPB_<n>` (from normalized `OPB:<n>`) | [Sourced] code-observed pattern in `opbDisplayLink`; not an assertion about any particular class |
| Licensing/attribution | Retain source version and attribution; comply with OPB licensing metadata and BioPortal terms; any local copy must come from the official API or authorized OWL/CSV export | [Sourced] WCGW docs/opb.md |

**Access check in this session.** BioPortal website (`https://bioportal.bioontology.org/ontologies/OPB`) returned HTTP 403; the BioPortal REST API returned HTTP 401 (unauthorized — requires `BIOPORTAL_API_KEY`). Consequently **no specific OPB class IRI, label or definition was retrieved in this session, and none is asserted anywhere in the framework documents.** Retrieving actual OPB terms (e.g. to ground "speed", "visibility", "motion") is a concrete next step requiring a live BioPortal API key.

**Never invent OPB classes or IRIs.** If no matching OPB term is found or verified, the record states `none` or `out-of-scope` with the lookup recorded as provenance.

## 2. What OPB is not (rules)

- OPB is not an ontology of operating envelopes, geofencing, communications policies, or ISO 17757 conformance (no such correspondence is evidenced).
- OPB is not irrelevant to engineering because it is called the Ontology of Physics for Biology. The name describes scope of content, not a prohibition on engineering use.
- OPB is not redefined, extended, or rewritten by OPBPSPPCDD.
- The absence of a demonstrated OPB mapping in any repository is not proof of incompatibility or irrelevance; it is an absence of demonstrated mapping.

## 3. Other ontological foundations (BFO, DOLCE, TUpper, UFO)

WCGW research documentation (`wcgw-com/src/research/opbpsppcdd.md`, referenced in the correspondence draft) acknowledges BFO, DOLCE, TUpper and UFO **contextually**, without redefining OPB. The inspected workspace contains:

- no details of any alignment between OPB and BFO/DOLCE/TUpper/UFO,
- no IRIs from those foundations,
- no commitment to adopt any of them.

**Position.** These foundations are recorded as acknowledged contexts, not as adopted foundations. Any alignment of OPBPSPPCDD with BFO, DOLCE, TUpper or UFO requires separate investigation and human agreement; it is deferred beyond Phase One. Nothing in this document concludes that OPB is incompatible with any of them, nor that any of them is required.

## 4. Correspondence types

When relating OPBPSPPCDD concepts to external vocabularies or standards, correspondence is recorded as one of:

- **exact** — verified same meaning (requires verified clause references and verified OPB terms),
- **partial annotation** — an OPB term partially grounds a physical aspect of a concept (e.g. a physical quantity referenced by an envelope),
- **related** — adjacent or neighbouring concepts without equivalence,
- **engineering-only** — meaningful in the engineering implementation but has no external-ontology counterpart,
- **none / out-of-scope** — no correspondence; explicitly recorded as such with lookup provenance.

Exact correspondence is never claimed from shared terminology alone. Normative claims about ISO 17757:2019 that rest on repository evidence rather than the published standard text are flagged "[FLAGGED — needs verification against published ISO 17757:2019]"".

## 5. Recording rules

For every OPB term used in the framework or its mappings, record:

1. the exact OPB IRI (verified via BioPortal),
2. the label (`prefLabel`) and definition as returned by BioPortal,
3. the BioPortal class URL,
4. the lookup date, reviewer, and access context (API key required),
5. the correspondence type and rationale,
6. the version/attribution/licensing metadata observed for OPB.

Where evidence is insufficient, say so; do not substitute a plausible-sounding term.