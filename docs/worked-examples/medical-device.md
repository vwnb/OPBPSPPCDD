# Medical-device Worked Example (Canonical Dataset)

- Canonical data: `../../rdf/examples/medical-device.trig`
- Interchange view: `../../rdf/examples/medical-device.jsonld`
- Source narrative: `../worked-example-medical-bridge.md`

## Preserved distinctions

- Hazard / hazardous situation / harm / risk-control measure / constraint / benefit-risk analysis / test case are distinct typed nodes.
- Risk estimates are explicit nodes with phase (`initial`/`residual`), severity, probability, acceptability.
- Test cases are explicitly `we:executionStatus "not_executed"`.
- Benefit-risk analysis is explicitly `we:reviewStatus "unaccepted_draft"`.
- OPB correspondences use verified BioPortal IRIs as candidate targets with `reviewStatus`/`groundingCoverage`; no OPB class typing is asserted.
- Missing DEPENDS_ON from a dependent artifact to the constraint is recorded as a review finding, not a fake edge.

## Verification

Query: `../../rdf/queries/medical_risk_trace.rq` traces hazard -> hazardous situation -> harm, with controls and initial/residual acceptability.

## Non-claims

Generic pattern only. No validated safety case, no functional-safety claim, no regulatory-compliance claim. ISO 14971 mapping is preliminary/unverified.
