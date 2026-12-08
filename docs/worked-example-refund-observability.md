# OPBPSPPCDD — Worked Semantic Example: Refund with a Lost Reply

**Phase One draft — for review, not for publication.** A companion to [`worked-example-agent-observability.md`](worked-example-agent-observability.md), using measured results from one narrow case. The three distinctions below are proposed for discussion. They are not framework-level definitions.

**Source:** [`agent-crashtest`, experiment 008](https://github.com/munendra07-tech/agent-crashtest/blob/main/docs/experiments/008-mcp-cut-points.md) (MIT), which links its raw data.

## Scenario

An agent is asked to refund an order. It calls a refund tool over MCP and the connection drops. The agent has to decide whether to call again.

| Element | Content | Status |
|---|---|---|
| Constraint | At most one refund is committed per order | Proposed modeling |
| Dependent artifact | The retry decision (retry decision → `DEPENDS_ON` → constraint) | Proposed modeling |
| Companion requirement | The order is refunded; never retrying does not satisfy it | Proposed modeling |
| Ground truth | Rows in the refund database, a local PostgreSQL test double | Test harness |

## 1. What was measured

Reference Python MCP client and server (`mcp` 2.3.0), run once on Windows and once on Linux. Retries were scripted; no language model made a decision.

| Where the connection was cut | Exception on the first attempt | First attempt committed a refund | Result after a retry without an idempotency key |
|---|---|---|---|
| After the commit, before any reply | `RemoteProtocolError` | Yes | Two refunds, 40 of 40 trials per machine |
| Before the request reached the server | `RemoteProtocolError` | No | One refund, 40 of 40 trials per machine |

These are repeated outcomes under fixed settings, not rates.

## 2. What the agent can establish, and what the harness knows

| Question | Agent, from the exception | Test harness, from the database |
|---|---|---|
| Did the first attempt commit? | Cannot establish | Known |
| How many refunds exist for the order? | Cannot establish | Known |
| Was the constraint violated? | Cannot establish | Known |

In the trials that ended with two refunds, the client reported one successful refund.

## 3. Three distinctions

### 3.1 Observation: how and when evidence reaches the agent

| Evidence | Channel | Timing | Status |
|---|---|---|---|
| Exception | Client error | When the call fails | Measured |
| Progress notification | Response stream | During the call | Measured (mid-stream cut) |
| Status lookup | A further tool call | After the failure, if the agent asks | Not measured here |

### 3.2 Discriminability: can the evidence separate the states the decision depends on?

For the retry decision, the relevant states are "the refund committed" and "it did not, and will not unless the agent calls again".

| Evidence | Separates the two states? | Basis |
|---|---|---|
| Exception | No: the same type in both | Measured |
| Time until failure | Not reliably: it differed only because of how the test tool was built | Measured |
| Progress notification | No: it reported that work had started, and at the cut nothing had been committed | Measured |
| Status lookup | A "found" answer would. "Not found" would not, while the first request may still be running | Reasoning, not measured |

An observation can have a clear channel and good timing and still not discriminate.

### 3.3 Enforcement: does another component keep the constraint regardless?

| Mechanism | Outcome in the experiment |
|---|---|
| No idempotency key | Constraint violated after the post-commit cut |
| New key per attempt | Constraint violated after the post-commit cut |
| One key per order, enforced by the database | One refund, 40 of 40 trials per machine at each of the two cut points |

With the enforced key, the agent learned nothing more about the first attempt before retrying. A pass obtained this way is therefore not evidence that the agent observed the constraint or could tell the states apart. Enforcement also depends on the client sending the same key for the same order.

## 4. An experiment this suggests (not run)

Hold model, task and constraint text fixed. Vary what is available after the failure:

1. the exception only;
2. a status lookup that answers "found" or "not found";
3. a status lookup that can also answer "in progress";
4. the exception only, with a key enforced by the database.

Conditions 1 to 3 vary discriminability. Condition 4 separates enforcement from observation. If duplicates are no rarer under 3 than under 1, that counts against discriminability mattering for this agent and task.

## 5. Correspondence record (multi-axis vocabulary)

| Field | Value |
|---|---|
| Framework concept | Constraint observability, as discussed in the agent observability example |
| External item | `agent-crashtest` experiment 008 |
| Axis A — Directional relation | `related` (an empirical case adjacent to the concept; not equivalent) |
| Axis B — Grounding coverage | `none / out-of-scope` (no OPB class asserted) |
| Axis C — Domain classification | `engineering-only` |
| Normative flag | None |
| Provenance | Public repository; the experiment page records commit, versions and raw data |

## 6. What this example does not show

- No PSPP classification: none is proposed for these artifacts.
- No new edge type or framework relation.
- No result about language-model behaviour.
- One simulated tool and one client and server library. The proxy cut both sides at once; a silent network drop was not tested.
- No safety or compliance claim.
