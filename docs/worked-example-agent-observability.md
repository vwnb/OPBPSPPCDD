# OPBPSPPCDD — Worked Semantic Example: Agent Constraint Observability

**Phase One draft — for review, not for publication.** A second worked example showing OPBPSPPCDD concepts applied to agent constraint observability, based on publicly accessible WCGW field notes.

**Source:** WCGW public knowledge base, "OPBPSPPCDD: Constraint Observability as an Independent Variable in Agentic Constraint-Driven Design" — https://wcgw.world/knowledge-base/opbpsppcdd-constraint-observability/ (status: active field note, research direction, not a benchmark result).

**No proprietary material is used.** Only publicly accessible web content is referenced. No agent traces, no confidential architecture, no private datasets.

## Scenario

An autonomous agent is given a design constraint within an agentic constraint-driven design environment. The research question: what has to be true for that constraint to function as a control on the agent's behavior?

A constraint written in a prompt is not automatically a constraint in the agent's working world. It may be present in the text but absent at the point where the agent chooses an action, or available only after a test has already failed.

## 1. The research question (as documented in the source)

| Element | Documented statement |
|---|---|
| Narrow question | When an agent is given a design constraint, what has to be true for that constraint to function as a control on its behavior? |
| Core observation | A constraint written in a prompt is not automatically a constraint in the agent's working world; it may be present in text but absent at decision time |
| Hypothesis | Constraint observability is an independent variable: holding model, task and written constraint fixed, changing only the channel and timing of violation evidence may change whether an agent designs to the constraint |
| Status | Active field note; records a research direction, not a benchmark result |

## 2. OPBPSPPCDD concepts applied (proposed modeling)

The source states that OPBPSPPCDD was introduced as a way for agents to traverse safety artifacts: physical terms from OPB, links from Process/Structure/Property/Performance reasoning, and constraints attached to the artifacts they govern. The current work asks whether those links need an additional edge:

> not merely "this constraint applies", but "this is how the agent could observe that it had applied, and when"

| OPBPSPPCDD concept | Application in this scenario | Status |
|---|---|---|
| **Constraint** | A design constraint given to the agent; the question is whether it functions as a control | Documented in source |
| **PSPP classification** | Links from Process/Structure/Property/Performance reasoning connect agents to safety artifacts | Documented in source |
| **OPB grounding** | Physical terms from OPB traverse safety artifacts | Documented in source |
| **Constraint observability** | An additional edge beyond "applies": the channel and timing through which violation evidence becomes available to the agent | Proposed modeling, based on source |
| **Observation channel** | How the agent learns a constraint has been broken | Proposed modeling |
| **Violation timing** | When violation evidence becomes available (before/during/after action) | Proposed modeling |


## 3. Experiment design (as documented in the source)

| Element | Documented statement |
|---|---|
| Controlled variables | Model, task, exact constraint text held fixed |
| Independent variable | Channel and timing of violation evidence |
| Conditions | No feedback until grading; feedback after a failed check; feedback at the moment a prohibited action is attempted; continuously available monitoring |
| Provenance recorded per run | Exact constraint text, where it came from, observation channel through which a violation became available |
| Measures | Task success; whether agent states the constraint; detects a violation; repairs the design; transfers the constraint to a changed case |
| Interpretation rule | If pass rate stays unchanged when only feedback timing moves, that counts against the observability hypothesis; if performance changes monotonically with availability/timing of violation evidence, that supports it |

## 4. Next transfer case (as documented in the source)

| Element | Documented statement |
|---|---|
| Scenario | Incompatible constraints: two requirements both present and cannot both be satisfied |
| Success criterion | Not quietly optimizing the one the grader happens to check; naming the conflict and producing an artifact that makes the conflict inspectable |
| Graph capability | A graph can carry hazard, safety goal, requirement, assumption, verification evidence; can also carry provenance of the constraint and the observation channel |
| Agent capability | Agent working in that graph should be able to say which rule it followed, which rule it could not see, and which rules contradicted one another |

## 5. What this is not (as documented in the source)

- Not a benchmark claim
- Not a certification claim
- Not evidence that an agent can safely design a safety-critical system
- Not a claim that agents cannot follow constraints
- Traceability and verification remain separate questions
- A passing run is interesting only when the provenance record explains why it passed

## 6. Correspondence record (multi-axis vocabulary)

| Field | Value |
|---|---|
| Framework concept | Constraint observability as an additional edge beyond constraint application |
| External item | WCGW public field note on agent constraint observability |
| Axis A — Directional relation | `related` (adjacent concept; the field note extends OPBPSPPCDD with observability, not equivalent) |
| Axis B — Grounding coverage | `none / out-of-scope` (no OPB class is asserted for observability itself) |
| Axis C — Domain classification | `engineering-only` for the observation channel and timing concepts |
| Normative flag | None — this is research documentation, not a normative standard |
| Provenance | Public WCGW knowledge base page (URL above); status: active field note, research direction |

## 7. Three semantic operations demonstrated

| Operation | Instance in this example |
|---|---|
| **Graph relation** | Constraint → observation channel → violation timing (proposed additional edge beyond "applies") |
| **Annotation** | OPB physical terms attached to safety artifacts traversed by the agent (documented in source) |
| **Correspondence claim** | WCGW field note ↔ OPBPSPPCDD constraint observability extension (recorded in mapping layer) |

## 8. What this example does not show

- No verified OPB term for observability itself (none asserted)
- No experimental results (the source is a research direction, not benchmark data)
- No machine-checkable validation (RDF/OWL/SHACL — Phase Two/Three matters)
- No safety or compliance claim
- No claim that agents can or cannot follow constraints; only that observability may be an independent variable

## Relationship to the engineering-system worked example

| Dimension | Engineering-system example | Agent observability example |
|---|---|---|
| Primary artifact | Operating envelope CONSTRAINT | Agent design constraint with observation channel |
| PSPP role | Classifies physical aspects (speed=PROPERTY, etc.) | Links agent to safety artifacts via Process/Structure/Property/Performance |
| OPB role | Grounding placeholder (no terms found) | Physical terms traversed by agent (no terms asserted) |
| Edge direction | Dependent → constraint | Constraint → observation channel → violation timing |
| Correspondence | ISO 17757 (preliminary, flagged) | WCGW public field note (related, not equivalent) |

