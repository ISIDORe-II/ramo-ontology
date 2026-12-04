# Maintaining RAMO

## Install the staging menu

The bound project needs **both** [RAMO.gs](Gscript/RAMO.gs) and [ExternalTerms.gs](Gscript/ExternalTerms.gs). After the alpha migration, choose **RAMO → Update resource wording and external terms**, then **Sync to staging**. The update looks up fields by class and property, not by a fixed row number. Running the update again will not insert duplicate fields. It does not publish to GitHub.

1. **Shared RAMO authoring Sheet only:** replace the copied EVORAO menu handlers with [Gscript/RAMO.gs](Gscript/RAMO.gs). Check for old EVORAO triggers. Reload the Sheet. If still on the pre-alpha fields, apply the reviewed migration once; check the derived tabs. Do not edit the original EVORAO Sheet.
2. **Private standalone Apps Script project, editable only by the release maintainer:** install [Gscript/publisher/Publisher.gs](Gscript/publisher/Publisher.gs). Enable advanced **Drive API v3**. Set script properties `RAMO_SHEET_ID`, `RAMO_MAINTAINER_EMAIL` and `RAMO_GITHUB_TOKEN`. Use a RAMO-only credential with repository Contents write, not an EVORAO token; protect main. Deploy as a web app **execute as me / only myself**. Never place the token or privileged publisher code in the publicly editable bound script.
3. Put the publisher's deployed URL in the **bound** script property `RAMO_PUBLISHER_URL`. In RAMO GitHub Actions, set repository variable `RAMO_SHEET_ID` to the same Sheet ID. The runner needs read access to the export. Enable the staging workflow and allow its successful job to push to staging. No Google API key is needed for an anonymously readable export.

## Run a sync

From **RAMO → Staging: validate a change**, enter the change note and confirm. The publisher records date, branch, pre-log Drive revision and note in Log columns A–D, preserving the EVORAO template convention. Columns E–F store queue status and the triggering commit. “Queued” is not a successful build; follow the staging Actions run for the result. A failed submission stays in the Sheet. The reason is not copied into Git.

The request commit contains only the revision, model version and SHA-256 of the public columns used by the importer. The publisher takes the revision *before* appending the log and reads the model version/fingerprint *after* recalculation. The log write can itself create another Drive revision. We do not guess the next revision or claim that a mutable export is an immutable historical one. If the public inputs have since changed, the build stops rather than labelling those edits with the old revision. Retry transient errors by rerunning the failed GitHub Actions run; for changed inputs submit a fresh request.

The runner downloads the workbook privately, checks its public-column fingerprint, loads the native tabs through SchemaSheets, and generates the YAML, OWL, SHACL, application formats and LinkML documentation. A validated build updates the generated files, `metadata_version` and `sync/built.json` together on staging. No raw workbook, internal notes, or private import log is uploaded. Ordinary staging pushes rebuild the committed YAML without writing a fictitious Sheet revision. Git history retains older candidate outputs.

## Review and publication

Before merging staging into main, review the generated files and the exchange tests. The SHACL shapes cover shared fields and selected exchange constraints, not every local workflow rule. The LinkML outputs are secondary representations, not replacements for the RDF node-kind checks.

The proposed HTML landing page for **https://w3id.org/ramo/** is **https://isidore-ii.github.io/ramo-ontology/**. It is the generated documentation, not the GitHub repository browser. When a reviewed version reaches main and Pages is configured, the Pages job builds the site from `docs/` and includes `downloads/ramo.owl.ttl`, `downloads/ramo.shacl.ttl` and `downloads/ramo_schema.yaml`. The staging job does not deploy Pages.

After verifying that the site and downloads return successfully, submit the W3ID rules separately: HTML/default → documentation index; explicit Turtle request → OWL Turtle download. Test both representations, their media types and redirects before announcing the prefix. Term IRIs must be checked separately (for example `ramo/AccessRequest` against its term page); a successful namespace-root test alone is insufficient. A later BioPortal entry can be linked from the documentation without changing the namespace.
