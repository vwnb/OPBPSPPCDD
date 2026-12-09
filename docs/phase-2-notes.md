4. **Stable, human-readable IRIs; single namespace.**
   - Base (placeholder, change in one place): `https://wcgw.world/ns/bridge#`
   - Style: hash namespace (consistent throughout); stable across releases.
   - Prefix: `bridge:`.
   - Version IRI strategy: the namespace is stable across releases; versioned ontology documents are identified via `owl:versionIRI` (e.g., `https://wcgw.world/ns/bridge/1.0.0/`). Old version IRIs remain accessible for backward compatibility. See issue #8 for full strategy.