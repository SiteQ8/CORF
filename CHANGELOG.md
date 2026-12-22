# Changelog

## December 2026

- New front page with one sub domain to try, a notice on the first visit and a tour. The workbook has a tour of its own.
- New look for the workbook, on a phone as well as a desk.
- Printing gives the overview, the dashboard and the gaps, whatever tab is open. It used to print the open tab only.
- A maturity level above Ad hoc no longer counts once one of its controls is marked non compliant.
- Domains carry the numbers of the document, so 8.1 stands under 8. The radars have their numbers and a list of the domains.
- Notes that hold HTML are shown as text.

## v0.2.0

- New Gaps tab. Every control marked non compliant within the applicable scope becomes a gap with a priority, an owner, a target date, a status and an action. It has a summary and a CSV export, and travels in the JSON export with the rest of the assessment.
- The workbook draws correctly on older browser engines.

## v0.1.0

First release.

- Workbook for the CBK Cyber and Operational Resilience Framework v1.0, in one file that runs offline: Statement of Applicability by domain and sub domain, state and evidence for each control, maturity on five levels with Baseline and above locked until the sub domain is fully compliant, a dashboard, JSON export and import.
- List of the controls (`docs/corf-catalog.json`): 3 baselines, 27 domains, 93 sub domains, 874 of 876 controls.
- Script that reads the list out of the PDF (`extract_catalog.py`).
