# Phase 3 Notes — OWL Bridge, OPB Integration Tiers, and Validation

**Status:** Phase 3 (OWL bridge + validation profile). This extends Phase 2 without redefining OPB, PSPP, or CDD, and without copying OPB axioms.

## Why Phase 3 changed the OPB link strategy

Phase 2 used `bridge:classifiedAs` as a weak annotation-only pointer (`owl:AnnotationProperty`, not `rdf:type`) to avoid OWL consequences. That is safe but insufficient as the overall integration strategy because it cannot express justified formal OPB semantics.

Phase 3 keeps `classifiedAs` as a lightweight convenience pointer, but adopts a 3-tier model.

## 3-tier OPB integration model

### Tier 1 — Formal classification/alignment (justified only)
Use standard RDF/OWL semantics when a WCGW concept genuinely corresponds as an OPB instance/class alignment:
- instance-level: `ex:node rdf:type <opb:SomeClass>` (in an alignment graph)
- class-level: `ex:WcgwClass rdfs:subClassOf <opb:SomeClass>` or `owl:equivalentClass <opb:SomeClass>`
- no `owl:sameAs` unless identity is actually proven

Constraints:
- only verified OPB IRIs (BioPortal/source verified);
- only with human-reviewed justification and provenance;
- never blanket-applied to all concept nodes;
- never inferred from label similarity;
- recorded in a separate alignment graph/file (`rdf/examples/opb-alignment-example.ttl` pattern), with a `bridge:AlignmentAssertion` provenance record.

This gives real OWL semantics to justified assertions.

### Tier 2 — Qualified semantic correspondence (no false equivalence)
When equivalence/instantiation/subclassing is not justified, use a `bridge:Correspondence` record:
- `bridge:hasCorrespondence` links a `ConceptNode` to a correspondence node;
- `bridge:targetTerm` points to the external OPB IRI;
- `bridge:correspondenceRelation` gives a controlled directional value (`exact|broader|narrower|related`);
- `bridge:groundingCoverage` gives controlled coverage (`full|partial|none`);
- `bridge:justification`, `bridge:reviewStatus`, `bridge:sourceReference` capture provenance.

This preserves the canonical OPB IRI for lookup/reasoning workflows but creates no class-membership or subsumption entailment.

### Tier 3 — WCGW-native engineering relationships (own semantics)
WCGW/CDD/host graph relations (e.g. DEPENDS_ON, MITIGATES) remain WCGW-native. The bridge does not redeclare them, does not make them subproperties of OPB properties, and does not impose OPB domains/ranges on them.

## How this preserves OPB semantics without conflating layers

- **OPB semantics preserved:** Tier 1 uses OPB IRIs in standard OWL/RDF positions; Tier 2 references canonical OPB IRIs without rewriting OPB definitions.
- **No OPB axiom copying/import in-repo:** the bridge vocabulary and examples do not import OPB or copy OPB axioms. `rdf/opbpsppcdd-bridge-alignment-profile.ttl` imports only the bridge and documents that a deployment may load a verified OPB ontology + reviewed alignments.
- **No conflation:** formal OPB typing is opt-in and justified (Tier 1); uncertain matches stay qualified (Tier 2); WCGW engineering relations keep native semantics (Tier 3).
- **Reasoning across layers:** load verified OPB ontology + bridge + reviewed alignment graph in a reasoner/deployment profile. The bridge core alone remains safe/minimal.

## Phase 3 artifacts

- `rdf/opbpsppcdd-bridge.ttl` — OWL bridge vocabulary (source of truth)
- `rdf/opbpsppcdd-bridge.context.jsonld` — JSON-LD context
- `rdf/opbpsppcdd-bridge.shapes.ttl` — SHACL validation shapes
- `rdf/opbpsppcdd-bridge-alignment-profile.ttl` — optional deployment profile (imports bridge only; no OPB import/copy)
- `rdf/examples/concept-examples.jsonld` — concept-node examples with qualified correspondence (Tier 2) + weak pointer
- `rdf/examples/opb-alignment-example.ttl` — separate Tier 1 formal alignment example (placeholder OPB IRI, provenance)
- `scripts/validate_phase2.py` — parse/structure/SHACL checks (name kept stable; validates Phase 3 artifacts)

## OWL/SHACL decisions

- `ConceptNode`, `PSPPDimension`, `CDDConceptType`, `Correspondence`, etc. are `owl:Class`.
- `psppDimension` is an `owl:ObjectProperty` and `owl:FunctionalProperty` (at most one dimension).
- `PSPPDimension` is equivalent to the enumeration of the four defined dimensions.
- The four PSPP individuals are declared mutually different.
- `cddType` is an `owl:ObjectProperty` to an extensible CDD concept type.
- `classifiedAs` remains an `owl:AnnotationProperty` (weak pointer only).
- SHACL enforces structural discipline: PSPP value/maximum one, correspondence target/relation required, alignment assertion subject/target/kind/justification/review status required.
- PSPP ordering and edge-direction rules remain deferred (no OWL/SHACL encoding yet).

## Open questions (next)

1. Publish versioned IRIs / ontology version metadata and stable context URL.
2. Real verified OPB alignment examples (BioPortal-backed, human-reviewed) in a separate alignment graph.
3. Whether to model formal alignment assertions as RDF-star / named-graph reification in addition to assertion records.
4. SHACL profiles for deployment-specific requiredness (e.g. require correspondence or formal alignment in some contexts).
5. PSPP ordering and host-relation direction constraints (SHACL), if/when agreed.
6. How host engineering relation vocabularies align to this bridge without inheriting OPB semantics.
