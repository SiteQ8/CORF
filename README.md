# <img src="docs/about/mark.svg" width="36" height="36" alt="" align="center"> CORF Workbook

<!-- film -->
![Ten seconds of the workbook: the last two controls of email security are met, level 3 can be chosen, and the result of the whole bank follows](docs/about/flow.gif)

A CORF self-assessment workbook with the text of the controls. It works out compliance and maturity for you.

**[Open it](https://siteq8.github.io/CORF/)** | [How it works](https://siteq8.github.io/CORF/about/) | [بالعربية](#بالعربية)
<!-- /film -->

CORF is the Cyber and Operational Resilience Framework that the Central Bank of Kuwait issued in December 2025, and the workbook follows version 1.0. It is one HTML file that runs in the browser, online or off, and what you write stays on your machine. Go straight to the [workbook](https://siteq8.github.io/CORF/workbook.html), or try one subdomain on the front page first.

For a first idea in thirty questions, use [CBK CORF Toolkit](https://siteq8.github.io/cbk-corf-toolkit/). To assess more than one bank and keep them apart, use [CORF Compliance Tool](https://github.com/SiteQ8/corf-compliance-tool).

## Use it

There is nothing to install. On the site, or in a clone of the repository, open `docs/workbook.html` and work through the tabs in this order:

1. **Applicability.** Mark each domain and subdomain as applicable or not, and write the reason for anything you leave out. This is the framework's Statement of Applicability, which works by domain and subdomain, not by control. What is left out does not count in any score.
2. **Assess, the controls.** Choose a subdomain and mark its controls compliant, non compliant or not applicable, with the evidence beside each one. The framework accepts a control as not applicable only with a written reason and the central bank's approval (section 5.2.1).
3. **Assess, the maturity.** Choose a level from one to five for the subdomain and write why. Levels three to five stay locked until every applicable control is compliant.
4. **Dashboard.** Overall compliance and maturity, a bar for each domain and a radar for each baseline.
5. **Gaps.** Every control marked non compliant, with a priority, an owner, a date and a status. The plan downloads as CSV.
6. **Data.** Export the assessment to a JSON file, load it on another machine, or print it to PDF.

The workbook saves in the browser's own storage. It has no server, no account and no tracking, and its security policy stops it from sending anything out.

## How the scores add up

- **Compliance** of a subdomain is the share of its applicable controls marked compliant. A control you have not marked yet counts as not compliant. A domain is the average of its subdomains, and the overall score is the average of the domains. So the two controls under Sub-Contracting weigh as much in the total as the 248 under Technology and Operations, and the result is best read by domain.
- **Maturity** is the level you set for each subdomain: 1 Initial, 2 Ad hoc, 3 Baseline, 4 Advanced, 5 Innovative. It is averaged in the same way. Baseline and above need full compliance in that subdomain.

## The controls

| Baseline | Code | Domains | Subdomains | Controls in the workbook | Stated by CBK |
| --- | --- | --- | --- | --- | --- |
| Cyber Resilience Baselines | CRB | 6 | 33 | 516 | 519 |
| Operational Resilience Baselines | ORB | 8 | 17 | 148 | 146 |
| Third-Party Risk Management Baselines | TPRM | 13 | 43 | 211 | 211 |
| **Total** | | **27** | **93** | **875** | **876** |

Chapter 1 of the document states a count for each baseline and no total, so 876 is their sum. The pages themselves number 875 controls, and the workbook holds all of them. In the same way the chapter states 87 control areas for the cyber baseline where 86 carry a number: the other is Red Teaming and Adversarial Simulations, a heading without one over controls 5.13.2.5 to 5.13.2.11. Two operational domains, third party resilience and cyber resilience, have no controls of their own and point to the other two baselines.

The list is in `docs/corf-catalog.json`: baselines, domains, subdomains, control areas and the text of each control. Numbers repeat from one baseline to the next, so every control also has a key such as `CRB:8.4.1.2`.

To read the controls out of the PDF again, save the framework as `corf.pdf` in this folder and run:

```
pip install pdfplumber
python3 extract_catalog.py
python3 build.py
```

`build.py` puts the list inside `_workbook_template.html` and writes `docs/workbook.html`.

| File | What it is |
| --- | --- |
| `docs/index.html` | The front page, with one subdomain to try |
| `docs/workbook.html` | The workbook, in one file |
| `docs/corf-catalog.json` | The list of controls |
| `_workbook_template.html` | The source of the workbook |
| `test/workbook.test.mjs` | The rules of the scores and the count of the controls, checked with `node --test` |

## What it does not do

- It is not the central bank's own toolkit, and it does not replace an assessor the bank has approved.
- It does not work out the supervisory tier, which the bank sets from an entity's inherent risk.
- The control text was read from the PDF by a script, and in one control, 3.2.2.1 of the third party baseline, the three lines of defense are given in short between square brackets. Check it against the [official document](https://www.cbk.gov.kw/en/images/corf-170113_v10_tcm10-170113.pdf) before formal use.
- It is in English only. For Arabic, and for what matches each control area in ISO 27001, PCI DSS and SWIFT, use [Sadu](https://sadu.3li.info/), the register of the framework that is kept up to date.

<!-- about -->
## In my textbook

<a href="https://cyberingulf.3li.info/"><img src="docs/about/books-en.webp" width="280" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

Appendix F of my textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/), goes through this framework one baseline at a time, and asks a bank to keep the evidence, the owner, the level and the plan for every area in one register. This workbook can be that register.

CORF Workbook is the work of [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait. [My other tools](https://github.3li.info/)

<br clear="both">

<div dir="rtl">

## بالعربية

<!-- film-ar -->
دفتر عمل يفتح في المتصفح وفيه نص ضوابط إطار المرونة السيبرانية، ويحسب لك الالتزام والنضج.

**[افتحها](https://siteq8.github.io/CORF/)** | [شرحها](https://siteq8.github.io/CORF/about/ar/)
<!-- /film-ar -->

<a href="https://gulfcyber.3li.info/"><img src="docs/about/books-ar.webp" width="280" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

فصل الحوكمة من كتابي [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/) يشرح هذا الإطار ومستويات نضجه الخمسة، فابدأ به إن كان الإطار جديدا عليك، وإذا أصدر البنك نسخة أخرى أعدت استخراج الضوابط منها ثم راجعت الفصل عليها.

&rlm;CORF Workbook من عمل [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات في الكويت، و[هذه بقية أدواتي](https://github.3li.info/ar/).

<br clear="both">

</div>
<!-- /about -->

## License

MIT. See [LICENSE](LICENSE).
