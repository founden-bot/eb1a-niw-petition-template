# EB-1A, NIW, EB-1B and RFE response letter templates (LaTeX and Word)

Four blank letters: three for researchers who file for themselves, and the one a university or company sends with an EB-1B petition. Each part comes with the reason it is there: the regulation, the passage of *Matter of Dhanasar*, or what USCIS's appeals office decided.

| Letter | LaTeX | Word | PDF |
| --- | --- | --- | --- |
| EB-1A petition letter | [eb1a-petition-letter.tex](eb1a-petition-letter.tex) | [.docx](eb1a-petition-letter.docx) | [.pdf](eb1a-petition-letter.pdf) |
| EB-2 NIW petition letter | [niw-petition-letter.tex](niw-petition-letter.tex) | [.docx](niw-petition-letter.docx) | [.pdf](niw-petition-letter.pdf) |
| EB-1B support letter (the employer's) | [eb1b-support-letter.tex](eb1b-support-letter.tex) | [.docx](eb1b-support-letter.docx) | [.pdf](eb1b-support-letter.pdf) |
| Answer to a request for evidence (RFE) | [rfe-response-letter.tex](rfe-response-letter.tex) | [.docx](rfe-response-letter.docx) | [.pdf](rfe-response-letter.pdf) |

<img src="preview/eb1a-1.png" alt="First page of the EB-1A petition letter template" width="420">

## How to use them

1. Red brackets are yours to fill in. In LaTeX each one is `\fillin{...}`; in Word it is highlighted.
2. The reasons are comment lines in the `.tex` files and margin comments in the `.docx` files. Delete them before you file.
3. Put every part in your own words. In a decision of July 6, 2026 the appeals office gave recommendation letters less weight because their language and structure were alike.
4. Number the exhibits in the order the letter first names them. The LaTeX package [exhibits](https://ctan.org/pkg/exhibits) (also on [GitHub](https://github.com/founden-bot/exhibits)) does it for you, with the list and the divider pages.

The `.tex` files compile with pdfLaTeX, XeLaTeX and LuaLaTeX. In Overleaf, choose New Project, then Upload Project.

**To get a letter with your own papers in it**, enter your name or ORCID iD at [frontierresearch.co/eb1a-niw-citations/petition-template](https://frontierresearch.co/eb1a-niw-citations/petition-template). It fills in your most cited papers, how many of the papers citing them come from neither you nor a co-author, your citations by year, and where you stand in your field, from OpenAlex. The RFE answer takes the count of the day you filed. Free, no account.

## What each part rests on

- **The ten criteria.** In 98 EB-1A appeals of 2026 by researchers and clinicians, scholarly articles stood in 75 of the 80 cases that settled the point, judging in 70 of 82, and original contributions in 9 of 67. So the letter spends most of its space on original contributions. [All ten, counted](https://frontierresearch.co/eb1a-niw-citations/criteria).
- **The final step.** 114 EB-1A appeals of 2026 were dismissed although three or more criteria stood, and 112 of them were lost at the final merits step. [How it was decided](https://frontierresearch.co/eb1a-niw-citations/final-merits).
- **NIW.** The letter follows the three prongs of *Matter of Dhanasar*, 26 I&N Dec. 884 (AAO 2016). Its endeavor part is built on the 50 endeavors the appeals office accepted among 439 NIW appeals of 2026: [read all 50](niw-endeavors-2026.md), or see [why 302 others were refused](https://frontierresearch.co/eb1a-niw-citations/proposed-endeavor). USCIS also wants Form ETA-9089, Appendix A, and a signed Final Determination with the petition ([USCIS](https://www.uscis.gov/working-in-the-united-states/permanent-workers/employment-based-immigration-second-preference-eb-2)).
- **EB-1B.** The employer files, so its offer comes first: 8 of the 47 EB-1B appeals decided since August 2020 turned on the offer, the years of experience or the ability to pay. In 28 the citations had not been compared with the field, or the comparison was not accepted. [What the 47 decided](https://frontierresearch.co/eb1a-niw-citations/eb1b).
- **RFE.** A petition is weighed as it stood on the day it was filed (8 CFR 103.2(b)(1)). At least 75 decisions of 2026 turned down evidence that came later, 11 of them over citations. [What to answer](https://frontierresearch.co/eb1a-niw-citations/request-for-evidence).
- **Where you stand in the field.** In a decision of February 11, 2026 the appeals office wrote that "None of the evidence from OpenAlex describes the method used to calculate the percentile figures provided". If you give a percentile, say who it compares you with, on what date, and how it was counted. [h-index percentiles for 249 fields by years since the first paper](https://github.com/founden-bot/h-index-percentiles) has the figures, the method and a sentence that carries it.

The regulation is quoted from [8 CFR 204.5](https://www.ecfr.gov/current/title-8/chapter-I/subchapter-B/part-204/subpart-A/section-204.5) and [8 CFR 103.2](https://www.ecfr.gov/current/title-8/chapter-I/subchapter-B/part-103/subpart-A/section-103.2) as of December 22, 2026. The counts come from the 997 decisions of 2026, and for EB-1B from the 47 since August 2020, on the [Administrative Appeals Office's list](https://www.uscis.gov/administrative-appeals/aao-decisions/aao-non-precedent-decisions). That office hears appeals of denied petitions, so the figures show why petitions failed, not how often they succeed.

## Also useful

- [Count your independent citations](independent-citations), without your own and your co-authors': a Python script and a Colab notebook on open data
- [50 NIW proposed endeavors that were accepted in 2026](niw-endeavors-2026.md), in the petitioners' own words ([CSV](niw-endeavors-2026.csv))
- [What 60 engineers proposed, and why it was refused](niw-engineers-refused-2026.md) ([CSV](niw-engineers-refused-2026.csv)): read it before you make a job your endeavor
- [What the office told 60 postdocs and PhD students](postdocs-phd-students-2026.md) ([CSV](postdocs-phd-students-2026.csv)): what the four who were found well placed had shown
- [Approval rates by quarter](https://github.com/founden-bot/uscis-eb1a-niw-approval-rates), as CSV from USCIS's own files
- [Petitions that were approved and published by their authors](https://frontierresearch.co/eb1a-niw-citations/petition-examples)
- [Who could write your recommendation letters](https://frontierresearch.co/eb1a-niw-citations/recommendation-letters), with an outline to send them
- [USCIS's Policy Manual on citations, word for word](https://frontierresearch.co/eb1a-niw-citations/policy-manual)

## Licence and limits

Use the letters in your own petition freely, with no credit. If you republish the templates themselves, credit Frontier under [CC BY 4.0](LICENSE).

This is general information, not legal advice. Fees and filing addresses change: take both from uscis.gov on the day you file.

Made by [Frontier](https://frontierresearch.co). Found a mistake? Open an issue.

中文版（说明为中文，信为英文）：[EB-1A、NIW 申请信和补件答复信模板](https://frontierresearch.co/eb1a-niw-citations/petition-template/zh)
