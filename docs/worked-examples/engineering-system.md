# Engineering-system Worked Example (Canonical Dataset)

- Canonical data: `../../rdf/examples/engineering-system.trig` (TriG, named graphs)
- Interchange view: `../../rdf/examples/engineering-system.jsonld`
- Source narrative: `../worked-example-engineering-system.md`
- Shared vocab: `../../rdf/worked-example-vocab.ttl`, core bridge `../../rdf/opbpsppcdd-bridge.ttl`

## What is represented

- Operating envelope as a `bridge:CONSTRAINT` concept node with queryable parameter values (`eng:maxSpeedKmh`, `eng:minVisibilityM`, `eng:requiresCommunicationsAvailable`, route zone).
- Safety function as a `bridge:SAFETY_FUNCTION` concept node with `eng:dependsOn` the envelope.
- Requirement as a separate `we:SAFETY_REQUIREMENT` node that `eng:refinesConstraint` the envelope.
- OPB lookups recorded as provenance (`speed`, `visibility`, `motion` query; no-match / candidate-rejected) — no OPB classes asserted.

## Verification

```bash
python3 scripts/validate_worked_examples.py
```

Query: `../../rdf/queries/engineering_envelope.rq` returns the envelope parameters, refining requirement, and dependent function in one row.

## Non-claims

No safety, functional-safety, or regulatory-compliance claim. ISO 17757 correspondence is recorded as related/preliminary-unverified.
