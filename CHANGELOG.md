# Changelog

## December 2026

- New front page with one subdomain to try, a notice on the first visit and a tour. The workbook has a tour of its own.
- New look for the front page and the workbook, on a phone as well as a desk: white sheets on a pale ground, and one green for what is met and what is chosen. Levels that are still closed are shaded.
- A page about how it works, with ten seconds of the workbook in use.
- Printing gives the overview, the dashboard and the gaps, whatever tab is open. It used to print the open tab only.
- With the keyboard you stay on the button you pressed. Every mark used to send you back to the top of the page.
- `node --test` checks the rules of the scores and the count of the controls.
- A maturity level above Ad hoc no longer counts once one of its controls is marked non compliant.
- Domains carry the numbers of the document, so 8.1 stands under 8. The radars have their numbers and a list of the domains.
- Notes that hold HTML are shown as text.
- Control 3.2.3.1 of the third party baseline is in the list, which now holds all 875 controls the document numbers. A saved assessment keeps its marks, and subdomain 3.2 has one more control to mark.
- Two texts had picked up the heading of what follows them (5.13.2.4 of the cyber baseline and 3.4.2.3 of the third party one), and 3.2.2.1 had lost its three lines of defense.
- Subdomain is one word throughout, as the framework spells it, also in the header of the CSV plan.
- `extract_catalog.py` no longer takes the numbered lines inside a control for new domains, and writes the keys and counts the workbook reads.

## v0.2.0

- New Gaps tab. Every control marked non compliant within the applicable scope becomes a gap with a priority, an owner, a target date, a status and an action. It has a summary and a CSV export, and travels in the JSON export with the rest of the assessment.
- The workbook draws correctly on older browser engines.

## v0.1.0

First release.

- Workbook for the CBK Cyber and Operational Resilience Framework v1.0, in one file that runs offline: Statement of Applicability by domain and subdomain, state and evidence for each control, maturity on five levels with Baseline and above locked until the subdomain is fully compliant, a dashboard, JSON export and import.
- List of the controls (`docs/corf-catalog.json`): 3 baselines, 27 domains, 93 subdomains, 874 of 876 controls.
- Script that reads the list out of the PDF (`extract_catalog.py`).
