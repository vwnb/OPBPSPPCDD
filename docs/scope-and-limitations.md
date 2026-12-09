# OPBPSPPCDD — Scope and Limitations

**Phase One draft + Phase 2/3 bridge-artifact notes — for review, not for publication.** Defines what OPBPSPPCDD addresses and what it does not, with six explicit distinctions. Normative claims about ISO 17757:2019 that rest on repository evidence rather than the published standard text remain flagged for verification.

## 1. What the framework addresses

- A conceptual vocabulary and terminology for integrating physical semantics (OPB), classification (PSPP), and explicit constraint-driven design (CDD) in engineering knowledge graphs.
- Rules for separating classification, ontological relationships, constraint application, evidence/provenance, and external correspondence.
- Rules for recording OPB terms with provenance and for avoiding unsupported equivalence claims.
- Case-study material limited to openly publishable, independently inspectable examples.
- Draft machine-readable bridge artifacts for review (RDF/OWL/JSON-LD/SHACL) and explicit notes on unresolved Phase 3+ work.

## 2. Six explicit distinctions

| Distinction | Explanation |
|---|---|
| **Conceptual framework vs formally released ontology** | OPBPSPPCDD Phase One is a conceptual specification. The repository now includes draft RDF/OWL/JSON-LD/SHACL bridge artifacts, but they are review drafts: no released ontology, no versioned/published namespace, and no permanent identifiers. |
| **Physical semantics vs engineering system semantics** | OPB grounds physical quantities, processes and entities (e.g. speed, motion). It does not model engineering-system categories such as "autonomous earth-moving machine system", safety functions, or ISO 17757 conformance. These belong to engineering system semantics and require other vocabularies. |
| **Graph completeness vs semantic correctness** | A complete graph pattern (e.g. every SAFETY_FUNCTION linked to a CONSTRAINT) demonstrates structural traceability only. It does not establish that the constraint content is semantically correct or complete for a site; WCGW itself states envelope completeness is "left to review". |
| **Traceability vs verification and validation** | Traceability records that a requirement or function is linked to evidence. It does not verify that the evidence is sufficient, valid, or that the system is safe. |
| **Engineering interpretation vs normative standards requirements** | WCGW documentation describes ISO 17757:2019 in engineering terms (operating envelope = route, zone, speed, visibility, communications; no ASIL/SIL/PL field). The normative text of ISO 17757:2019 is not present in the inspected workspace, so these descriptions are interpretations pending verification against the published standard. |
| **Machine-checkable conformance vs safety or regulatory compliance** | Even a fully machine-checkable ontology/SHACL profile would establish conformance to the specification only. It would not establish safety certification or regulatory compliance. OPBPSPPCDD makes no compliance claims. |

## 3. What the framework does not do

- Does not redefine OPB, functional safety, or ISO 17757:2019.
- Does not certify or attest safety, functional safety, or regulatory compliance.
- Does not describe or bind to WCGW's database schema as authoritative. WCGW is an implementation and research context; it is evidence, not the framework's authority.
- Does not assert OPB-to-ISO 17757 equivalence based on shared terminology.
- Does not prove operating-envelope completeness for any site.
- Does not provide a released/published ontology namespace, verified real OPB class mappings, or production validation/deployment profiles. Draft RDF/OWL/SHACL artifacts and a local validation script exist for review.

## 4. Handling of normative standards claims

Any statement about what ISO 17757:2019 normatively requires that is based only on WCGW repository evidence is flagged "[FLAGGED — needs verification against published ISO 17757:2019]". The normative standard text was not present in the inspected repository files.

## 5. Status

Pending human review and agreement. The six distinctions, the non-do list, and the normative-claim flagging are proposed framework positions awaiting confirmation.