# Agent-observability Worked Example (Canonical Dataset)

- Canonical data: `../../rdf/examples/agent-observability.trig`
- Interchange view: `../../rdf/examples/agent-observability.jsonld`
- Source narrative: `../worked-example-agent-observability.md`
- Field note source: https://wcgw.world/knowledge-base/opbpsppcdd-constraint-observability/

## Preserved epistemic distinctions

The dataset separates:

- **What the agent can observe** (`ag:AgentCanObserve`) — only evidence exposed by the configured channel/timing.
- **What the harness knows** (`ag:HarnessKnows`) — constraint text, provenance, configuration, grading outcome.
- **What was actually measured** (`ag:ActuallyMeasured`, `ag:NoMeasurementResults`) — no run measurements recorded; only measurement definitions.
- **What is proposed/hypothesized** (`ag:ProposedOrHypothesized`, `ag:ConstraintObservability` proposed) — research direction and expected effect.

## Verification

Query: `../../rdf/queries/agent_observability.rq` returns all observation-boundary rows and statuses.

## Non-claims

Not a benchmark, not certification evidence, not evidence of safe autonomous safety-critical design, and not a claim that agents cannot follow constraints.
