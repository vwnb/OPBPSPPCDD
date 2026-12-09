# Worked Examples Audit (Phase 4)

Audit of the three existing Markdown worked examples. Purpose: identify semantic content that must be preserved when making RDF datasets canonical.

## 1. Engineering-system example (`docs/worked-example-engineering-system.md`)

| Item | Kind | Current representation | Canonical mapping | Notes |
|---|---|---|---|---|
| Operating envelope (route Z1, speed <=25 km/h, visibility >=100 m, comms available) | constraint artifact + parameter values | Markdown table/text | `eng:OperatingEnvelope` node (`bridge:ConceptNode`, `cddType bridge:CONSTRAINT`), linked to parameter/condition nodes via domain properties; parameter values as literals | Values are example scenario data, not normative limits. |
| Speed limit | concept | table | `eng:SpeedLimit` (`bridge:ConceptNode`, PSPP PROPERTY, CDD concept type/property-like domain node) | OPB grounding out-of-scope. |
| Speed limiting function | concept | table | `eng:SpeedLimitingFunction` (`bridge:ConceptNode`, PSPP PROCESS, `cddType bridge:SAFETY_FUNCTION`) |  |
| Machine (vehicle) | concept | table | `eng:AutonomousMachine` (`bridge:ConceptNode`, PSPP STRUCTURE, `cddType bridge:ITEM`) |  |
| Braking performance | concept | table | `eng:BrakingPerformance` (`bridge:ConceptNode`, PSPP PERFORMANCE) |  |
| Visibility minimum | concept | table | `eng:VisibilityMinimum` (`bridge:ConceptNode`, PSPP PROPERTY) |  |
| Communications availability condition | concept/condition | text only | `eng:CommunicationsAvailability` node + literal/state | Needed for queryability of envelope. |
| Geofence route/zone Z1 | condition | text only | `eng:GeofenceZ1` / route constraint parameter |  |
| Safety requirement "shall limit..." | requirement artifact | table/text | `eng:SpeedLimitingRequirement` (`bridge:ConceptNode`, CDD type `SAFETY_REQUIREMENT` extension) | Distinct from constraint. |
| Constraint vs requirement distinction | assertion/relationship | narrative/table | represented by separate nodes + `eng:refinesConstraint` / `eng:constrains` links (domain) and explicit types | Must remain queryable. |
| DEPENDS_ON edge SAFETY_FUNCTION -> CONSTRAINT | relationship | text diagram | `eng:SpeedLimitingFunction eng:dependsOn eng:OperatingEnvelope` (domain relation, WCGW-native/Tier 3 style) | Direction preserved; not mapped to OPB property. |
| OPB lookups (speed/visibility/motion) | source/observation | table | `prov:Entity`/`we:LookupRecord` nodes with query, endpoint, date, result count | No OPB classes invented. |
| OPB result OPB_01245 candidate (motion) | external term candidate | table | correspondence/lookup result node with `bridge:targetTerm <http://purl.obolibrary.org/obo/OPB_01245>`? only if explicitly marked candidate; safer as lookup result IRI with reviewStatus rejected/not-applicable and provenance | Avoid formal assertion. |
| Correspondence to ISO 17757 operating envelope | correspondence claim | table | `bridge:Correspondence` node with target reference literal/IRI placeholder, relation related, coverage none/out-of-scope note, normative flag | Normative flag must remain. |
| Three semantic operations (relation/annotation/correspondence) | explanatory distinction | narrative | represented structurally by using different predicates/records; explained in Markdown | Narrative explanation stays in Markdown. |
| "No safety/compliance claim" | limitation | narrative | dataset metadata `we:nonClaim` / Markdown | Keep explicit. |

## 2. Agent-observability example (`docs/worked-example-agent-observability.md`)

| Item | Kind | Current representation | Canonical mapping | Notes |
|---|---|---|---|---|
| Design constraint given to agent | concept | narrative/table | `ag:AgentDesignConstraint` (`bridge:ConceptNode`, CONSTRAINT) |  |
| Constraint observability edge | proposed concept/relation | narrative | `ag:ConstraintObservability` / `ag:observationChannel` / `ag:violationTiming` domain model; `ag:hasObservationChannel`, `ag:hasViolationTiming` | Proposed/hypothesized status required. |
| Observation channel | concept | table | `ag:ObservationChannel` class/instances (none_until_grading, post_check, at_action, continuous_monitoring) |  |
| Violation timing | concept | table | `ag:ViolationTiming` values/nodes |  |
| Channel+timing conditions (4) | experimental condition | table | `ag:ExperimentalCondition` nodes with channel+timing |  |
| Controlled variables (model, task, exact constraint text) | experimental design | table | `ag:ExperimentDesign` properties |  |
| Independent variable | experimental design | table | `ag:independentVariable` |  |
| Provenance recorded per run | provenance requirement | table | `ag:RunProvenanceRecord` shape / example node | Distinguish required vs observed. |
| Measures (task success, states constraint, detects violation, repairs, transfers) | measurement definitions | table | `ag:MeasurementDefinition` nodes | "What was actually measured" in this field note: none/report-only. |
| Interpretation rule | hypothesis/test logic | table | `ag:InterpretationRule` node with epistemicStatus proposed | Narrative logic can remain partly Markdown. |
| Next transfer case (incompatible constraints) | proposed scenario | narrative | `ag:TransferCase_IncompatibleConstraints` with proposed status | Not executed. |
| Graph capability / agent capability claims | proposed capability | narrative | capability nodes with epistemicStatus proposed | Must not be stated as observed. |
| What agent can observe | epistemic distinction | requirement text | `ag:ObservableByAgent` assertions on observation channels/evidence |  |
| What experiment harness knows | epistemic distinction | requirement text | `ag:KnownByHarness` (constraint text, provenance, grading outcomes) |  |
| What was actually measured | epistemic distinction | requirement text | no run measurements; dataset contains only definitions and a `ag:MeasurementResult` absence note / empty collection | Explicitly empty. |
| What is proposed/hypothesized | epistemic distinction | requirement text | `we:epistemicStatus we:proposed` / `we:hypothesized` |  |
| Source field note URL/status | source/provenance | header/table | `prov:hadPrimarySource <https://wcgw.world/knowledge-base/opbpsppcdd-constraint-observability/>`; status active field note |  |
| No benchmark/certification claim | limitation | section | metadata + Markdown |  |

## 3. Medical-device example (`docs/worked-example-medical-bridge.md`)

| Item | Kind | Current representation | Canonical mapping | Notes |
|---|---|---|---|---|
| 14 concepts (ITEM/HAZARD/HS/HARM/CONSTRAINT/RCM/BRA/TC) | concepts | table | `bridge:ConceptNode` individuals with `cddType` extensions (`HAZARDOUS_SITUATION`, `HARM`, `RISK_CONTROL_MEASURE`, `BENEFIT_RISK_ANALYSIS`, `TEST_CASE`, `ITEM`) | Domain-specific CDD types added to example scheme extension, not forced into core. |
| PSPP classifications | annotation | table | `bridge:psppDimension` | Preserve questionable assignments as recorded; review notes separate. |
| OPB annotations (6 classes) | candidate correspondences | table | `bridge:Correspondence` records per concept with `targetTerm` real OPB IRI, relation/coverage/reviewStatus (partial/unsuitable, candidate) | No rdf:type to OPB classes. |
| OPB lookup provenance (BioPortal 2026-12-05) | provenance | text | `prov:Activity` / lookup record |  |
| Hazard chain LEADS_TO edges | relationships | text | `med:leadsTo` domain relations |  |
| MITIGATES edges (5) | relationships | text | `med:mitigates` domain relations | Keep direction as recorded; note conflation in review. |
| VALIDATES edges (3) | relationships | text | `med:validates` |  |
| Missing DEPENDS_ON to constraint | absence/limitation | analysis | represented as review finding / `we:MissingExpectedRelation` record; not a false edge | Important distinction. |
| Risk estimates (initial/residual) | assertions/data | table | `med:RiskEstimate` nodes with severity/probability/acceptability | Stored graph values, not clinical truth. |
| Risk acceptability policy matrix | policy/data | table | `med:RiskAcceptabilityPolicy` + rows |  |
| Benefit-risk analysis artifact (no acceptance) | artifact/assertion status | text | `med:BenefitRiskAnalysis` node with `we:reviewStatus "unaccepted_draft"` | No approval implied. |
| Test cases (no execution result) | verification artifacts | text | `med:TestCase` nodes with `we:executionStatus we:not_executed` |  |
| ISO 14971 correspondence | correspondence claim | table | `bridge:Correspondence`/claim record, relation related, flagged normative | No clause-number claims. |
| Permutation test/statistics | analysis evidence | table/text | `we:AnalysisResult` node with numeric literals and provenance; narrative interpretation in Markdown | Do not present as alignment evidence. |
| Findings for human review (11) | review findings | table | `we:ReviewFinding` nodes | Useful for query/report. |
| Non-claims (no safety case/compliance) | limitation | section | metadata + Markdown |  |

## Cross-cutting mapping decisions

- **Core bridge (`bridge:`)**: use for concept nodes, PSPP dimension, CDD typing, qualified correspondences, annotation pointers only where already justified.
- **Worked-example common vocab (`we:`)**: source/provenance metadata, epistemic status, review findings, lookup records, analysis results, non-claims.
- **Domain vocabs (`eng:`, `ag:`, `med:`)**: domain relations/artifact types not belonging in core bridge.
- **External vocabularies**: RDF/RDFS/OWL/XSD, PROV-O (`prov:`), DCTERMS (`dcterms:`) for source/citation; SKOS concepts where useful. No OPB ontology import.
- **Narrative-only**: rhetorical explanations, motivation, paper-style discussion, and "what this example does not show" prose remain Markdown but are linked from explanatory pages to dataset/queries.
