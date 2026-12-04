# RAMO 0.1.0-alpha.1 — staging only

Review the [OWL vocabulary](../ontology/ramo.owl.ttl), the [SHACL exchange shapes](../ontology/ramo.shacl.ttl), or the [LinkML source](../model/ramo.linkml.json). This is a working candidate, not an official release: the proposed namespace has not been registered by this build. CC0 1.0 applies to original RAMO material; external terms retain their own identifiers and provenance.

The source is a public-column projection of the native RAMO SchemaSheets workbook, incorporating the reviewed alpha changes. The raw workbook and internal notes are not release assets. The committed snapshot is authoritative for this candidate until the authoring copy is aligned and checked. This alpha represents shared data, not a workflow or access-control implementation. Its SHACL covers per-class cardinalities, ranges, external IRI node kinds, and selected controlled lists; it is not a complete implementation of every contextual rule considered during partner review. Foreign vocabularies are referenced, not bundled.

- Message has exactly one sender account and zero or more recipient accounts. A note attached for information needs no invented recipient. An external email can be attached as a file; it does not identify a local account.
- Panel membership, evaluation issuer, feedback author and recorded modifier identify accounts. A draft evaluation need not yet have an issuer. A certificate holder or party to an agreement is distinct from the user who recorded it.
- Person uses FOAF firstName and lastName directly. An interval's optional beginning/end are OWL-Time instants; each can carry a calendar date or an offset timestamp. An interior instant does not stand for a boundary.
- The fundingFallback property points to a named SKOS concept. The readable values are “continue without funding” and “withdraw if not funded”. Do not send a literal or define either value as a property in RDF.
- A requested resource is an external IRI; it need not be an EVORAO product or service.

## Staging from the Sheet

The owner should replace the copied EVORAO onOpen/menu handlers in the RAMO copy only with [RAMO.gs](../sheet/RAMO.gs), and review any copied triggers. Do not retain an EVORAO deploy action, and do not enter GitHub credentials in a shared script. Reload the Sheet. Use **RAMO → Apply reviewed alpha fields** once on the pre-alpha workbook. Check the derived tabs. Set the GitHub Actions repository variable **RAMO_SHEET_ID** to the ID of the RAMO copy to enable live source comparison.

Use **RAMO → Staging: validate a change** to record the reason on GitHub in the staging log. Committing there starts the staging workflow without requiring dispatch support on main. If the semantic source changed, export privately, run scripts/import_sheet.py on a recalculated source.xlsx in a private directory, review the public JSON diff, rebuild Turtle with scripts/build.py and stage the reviewed files. The check never commits mutable spreadsheet edits automatically. No release or merge is triggered by this menu. Review staging before any main merge, W3ID request or registry submission.
