<!-- logo -->
<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/about/logo-dark.svg">
    <img src="docs/about/logo.svg" height="84" alt="CORF Workbook">
  </picture>
</p>
<!-- /logo -->

# CORF Workbook

A workbook for assessing a bank against the Cyber and Operational Resilience Framework of the Central Bank of Kuwait (CORF), version 1.0 of December 2025. It is one HTML file that runs in the browser, online or off. It holds the text of each control, works out compliance and maturity from what you mark, and keeps everything on your machine.

Open it at **https://siteq8.github.io/CORF/**, or go straight to the [workbook](https://siteq8.github.io/CORF/workbook.html).

![The workbook on one sub domain, with its maturity level and its controls](docs/about/shot-en.webp)

## Use it

Visit the site, or clone the repository and open `docs/workbook.html`. There is nothing to install. Then work through the tabs in this order:

1. **Applicability.** Mark each domain and sub domain as applicable or not, and write the reason for anything you leave out. This is the framework's Statement of Applicability, which works by domain and sub domain, not by control. What is left out does not count in any score.
2. **Assess, the controls.** Choose a sub domain and mark its controls compliant, non compliant or not applicable, with the evidence beside each one. The framework accepts a control as not applicable only with a written reason and the central bank's approval (section 5.2.1).
3. **Assess, the maturity.** Choose a level from one to five for the sub domain and write why. Levels three to five stay locked until every applicable control is compliant.
4. **Dashboard.** Overall compliance and maturity, a bar for each domain and a radar for each baseline.
5. **Gaps.** Every control marked non compliant, with a priority, an owner, a date and a status. The plan downloads as CSV.
6. **Data.** Export the assessment to a JSON file, load it on another machine, or print it to PDF.

The workbook saves in the browser's own storage. It has no server, no account and no tracking, and its security policy stops it from sending anything out.

## How the scores add up

- **Compliance** of a sub domain is the share of its applicable controls marked compliant. A control you have not marked yet counts as not compliant. A domain is the average of its sub domains, and the overall score is the average of the domains.
- **Maturity** is the level you set for each sub domain: 1 Initial, 2 Ad hoc, 3 Baseline, 4 Advanced, 5 Innovative. It is averaged in the same way. Baseline and above need full compliance in that sub domain.

## The controls

| Baseline | Code | Domains | Sub domains | Controls in the workbook | Stated by CBK |
| --- | --- | --- | --- | --- | --- |
| Cyber Resilience Baselines | CRB | 6 | 33 | 516 | 519 |
| Operational Resilience Baselines | ORB | 8 | 17 | 148 | 146 |
| Third Party Risk Management Baselines | TPRM | 13 | 43 | 211 | 211 |
| **Total** | | **27** | **93** | **875** | **876** |

Chapter 1 of the document states a count for each baseline and no total, so 876 is their sum. The pages themselves number 875 controls, and the workbook holds all of them. In the same way the chapter states 87 control areas for the cyber baseline where 86 carry a number: the other is Red Teaming and Adversarial Simulations, a heading without one over controls 5.13.2.5 to 5.13.2.11. Two operational domains, third party resilience and cyber resilience, have no controls of their own and point to the other two baselines.

The list is in `docs/corf-catalog.json`: baselines, domains, sub domains, control areas and the text of each control. Numbers repeat from one baseline to the next, so every control also has a key such as `CRB:8.4.1.2`.

To read the controls out of the PDF again, save the framework as `corf.pdf` in this folder and run:

```
pip install pdfplumber
python3 extract_catalog.py
python3 build.py
```

`build.py` puts the list inside `_workbook_template.html` and writes `docs/workbook.html`.

| File | What it is |
| --- | --- |
| `docs/index.html` | The front page, with one sub domain to try |
| `docs/workbook.html` | The workbook, in one file |
| `docs/corf-catalog.json` | The list of controls |
| `_workbook_template.html` | The source of the workbook |

## What it does not do

- It is not the central bank's own toolkit, and it does not replace an assessor the bank has approved.
- It does not work out the supervisory tier, which the bank sets from an entity's inherent risk.
- The control text was read from the PDF by a script, and in one control, 3.2.2.1 of the third party baseline, the three lines of defense are given in short between square brackets. Check it against the [official document](https://www.cbk.gov.kw/en/images/corf-170113_v10_tcm10-170113.pdf) before formal use.
- It is in English only. For Arabic, and for what matches each control area in ISO 27001, PCI DSS and SWIFT, use [Sadu](https://sadu.3li.info/), the register of the framework that is kept up to date.

<!-- about -->
## The author and the book

<a href="https://cyberingulf.3li.info/"><img src="docs/about/books-en.webp" width="360" align="right" alt="The two books standing side by side, the English textbook in front and the Arabic reference behind it"></a>

CORF Workbook is by [Ali AlEnezi](https://3li.info), a senior security architect in Kuwait who leads security architecture at one of the largest financial institutions in the country and chairs cybersecurity risk committees in the financial sector in Kuwait and the Arabian Gulf.

Its information is used to update his textbook, [Cybersecurity in the Gulf](https://cyberingulf.3li.info/). A script reads the controls out of the central bank’s own document. If the bank revises it, the difference between the two lists shows which paragraphs of the book to change. It adds:

- The rule that ties maturity to compliance, with no Baseline level until every control is met (chapter 4, Laws, Regulations, and Standards)
- A full exercise on one sub domain, from the statement of applicability to the plan for its gaps (chapter 17, Financial Services Security)
- What the central bank asks for in continuity and recovery, control by control (chapter 23, Cyber Resilience and National Strategy)

The [About page](https://siteq8.github.io/CORF/about/) shows where each of these lands in the book.

<br clear="both">

<div dir="rtl">

## عن الأداة والكتاب

<a href="https://gulfcyber.3li.info/"><img src="docs/about/books-ar.webp" width="360" align="left" alt="الكتابان واقفان جنبا إلى جنب، المرجع العربي في الأمام والكتاب الإنجليزي خلفه"></a>

دفتر عمل تقيس به البنوك التزامها بإطار المرونة السيبرانية والتشغيلية الصادر عن بنك الكويت المركزي، فيه كل ضابط بنصه الإنجليزي، وتحسب فيه نسبة الالتزام ودرجة النضج مما تسجله.

الأداة من إعداد [علي العنزي](https://3li.info)، وهو مهندس وقيادي في أمن المعلومات يقود هندسة الأمن في إحدى كبرى المؤسسات المالية في الكويت، ويرأس لجانا لمخاطر الأمن السيبراني في القطاع المالي في الكويت والخليج العربي.

تستخدم معلومات الأداة في تحديث كتابه [«المرجع الخليجي الشامل في الأمن السيبراني»](https://gulfcyber.3li.info/).

يستخرج برنامج نص الضوابط من وثيقة البنك المركزي نفسها، فإذا عدلها البنك أظهرت المقارنة بين النسختين أي فقرات الكتاب تحتاج إلى تعديل.

- تمرين كامل على مجال فرعي واحد، يبدأ ببيان قابلية التطبيق وينتهي بخطة لسد الفجوات (الفصل 3، إدارة المخاطر)
- القاعدة التي تربط النضج بالالتزام، فلا يبلغ المجال الفرعي المستوى الأساسي قبل أن تكتمل ضوابطه (الفصل 4، الحوكمة والسياسات والأطر والامتثال)
- ضوابط البنك المركزي في الاستمرارية والتعافي بنصها (الفصل 16، استمرارية الأعمال والتعافي من الكوارث)

في [صفحة عن الأداة](https://siteq8.github.io/CORF/about/ar/) موضع كل إضافة من فصول الكتاب.

<br clear="both">

</div>
<!-- /about -->

## License

MIT. See [LICENSE](LICENSE).
