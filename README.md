# RAMO — Resource Access Management Ontology

RAMO is an implementation-oriented ontology designed to provide an interoperable semantic model for managing access to resources across independent organisations and systems, regardless of resource type, scientific domain, or access management platform. It enables the representation of resource access requests and their associated management processes while remaining independent of the ontologies used to describe the requested resources.

Developed in ISIDORe II, RAMO describes the request, its evaluation, decisions and provision. A requested resource is identified by its IRI; a catalogue does not need to use EVORAO to exchange a request.

**Staging candidate: 0.1.0-alpha.1.** Browse the [term reference](docs/index.md) or start with [Access request](docs/classes/AccessRequest.md). This branch is for review. The W3ID redirect, production documentation site and portal submission are not prerequisites for reviewing it and have not been activated by this build.

| Use | File |
| --- | --- |
| Read or query the ontology | [OWL/Turtle](models/owl/ramo.owl.ttl) |
| Validate RDF records | [SHACL shapes](models/subsidiary_models/shacl/ramo.shacl.ttl) |
| Inspect the shared schema | [LinkML YAML](models/ramo_schema.yaml) |
| Integrate with an application | [JSON Schema](models/subsidiary_models/jsonschema/ramo.schema.json), [JSON-LD context](models/subsidiary_models/jsonld/ramo.context.jsonld), [Python](models/subsidiary_models/python/ramo.py), [GraphQL](models/subsidiary_models/graphql/ramo.graphql) |

The subsidiary formats serve different uses. For instance, JSON can carry a resource IRI as a string; the JSON-LD context expands it to an IRI node, and the RDF shapes check that it is not a literal. The GraphQL schema is a generated type model, not an ordering API. GraphQL enum symbols use underscores where the shared labels have spaces.

Definitions for reused terms are credited to their respective publishers in the term pages under **See Also**. RAMO's CC0 dedication does not relicense third-party text. Sources include EVORAO, the FOAF Project, the SIOC Project, Dublin Core Metadata Initiative, W3C, SEMIC (CCCEV) and SPAR Ontologies (FRAPO). For the EU CAMSS Assessment Vocabulary (CAV), the term page links to the original definition instead of redistributing its wording. The properties shown on a reused class are the ones described in the RAMO exchange model, not the entire external vocabulary.

## Source and versions

The RAMO Google Sheet is the authoring source. Each staging sync records the maintainer's reason in its **Log** tab. After a successful build, `metadata_version` identifies the Google Drive revision recorded for the submitted edits; `sync/built.json` also records the fingerprint checked by the importer. These appear after the **first actual Sheet sync**. The initial alpha came from a reviewed snapshot, so no Drive revision is claimed for it. The ontology version is separate: the Sheet's model version plus the current alpha suffix.

The [maintainer guide](CONTRIBUTING.md) covers the menu, generation, validation and the planned W3ID landing page. Original RAMO material is made available under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/); referenced terms retain their own identifiers and provenance.
