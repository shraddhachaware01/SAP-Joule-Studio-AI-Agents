# Financial Closing Assistant Extension

An **extension concept** for SAP's Financial Closing Assistant, designed in SAP Joule Studio during the 24-hour practice access for the SAP Certified – Joule Studio Developer certification.

It adds company-specific escalation rules on top of the existing assistant to help finance teams spot critical risks and prioritise financial closing activities. The scenario and data are fictional practice material, and the extension is strictly read-only and advisory: it flags and summarises, it does not post or change anything.

## Escalation rules

- **Critical:** posting errors exceeding €100,000.
- **Urgent:** incomplete closing tasks with fewer than four hours remaining.
- **Flag:** overdue tasks that block downstream activities.

The extension generates prioritised summaries with references and recommended next steps, while preserving the existing assistant's capabilities.

## Files in this folder

- `extension.yaml` — the agent extension definition.
- `asset.yaml` — extension asset metadata.
- `solution.yaml` — solution definition.
- `PROJECT-INTENT.md` — the intent document generated from the scenario description.
- `PRODUCT-REQUIREMENTS.md` — the generated product requirements document. Target metrics in these documents are scenario targets, not measured results.

## Status

This is a learning/portfolio concept from the SAP practice environment, not a production deployment. No tests are included for this extension.
