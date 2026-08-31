# Changelog

## v0.2.0

- New **Gaps and remediation** tab in the workbook. Every control marked Non compliant within the applicable scope becomes a tracked gap with a priority, owner, target date, status, and remediation action. Includes a summary (open gaps, high priority, remediation progress) and a one click CSV export of the remediation plan. The register is grouped by baseline, domain, and sub domain, and travels inside the JSON export with the rest of the assessment.
- Reliability fix: replaced direct NodeList iteration so the workbook renders correctly on older browser engines as well as current ones.
- Explainer updated to a six step walkthrough covering the remediation step.


## v0.1.0

First release.

- Offline, self contained assessment workbook (`docs/workbook.html`) for the CBK Cyber and Operational Resilience Framework v1.0.
  - Statement of Applicability at the domain and sub domain level, with justification and exclusion from scores.
  - Control level assessment: Compliant, Non compliant, or Not applicable, with an evidence note per control.
  - Sub domain maturity on the five level scale, with the CORF progression rule enforced: Baseline or higher is locked until the sub domain is fully compliant.
  - Live roll up of compliance and maturity from sub domain to domain to overall.
  - Dashboard with per domain compliance bars and a per baseline maturity radar.
  - JSON export and import, and a print clean report. All data stays in the browser.
- Explainer and how to use guide (`docs/index.html`).
- CORF control catalog as open data (`docs/corf-catalog.json`): 3 baselines, 27 domains, 93 sub domains, 874 of 876 controls.
- Reproducible catalog extractor (`extract_catalog.py`).
