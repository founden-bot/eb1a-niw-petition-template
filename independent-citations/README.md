# Independent citations: who cites you, without yourself and your co-authors

A small Python script that reads every paper citing a researcher and sorts each one as **self** (the researcher is an author), **co-author** (someone they have published with is an author) or **independent** (nobody they have published with is an author).

Google Scholar shows one total and has no filter for this. Scopus and Web of Science can leave out self-citations, but not papers by someone you worked with on a different paper.

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/founden-bot/eb1a-niw-petition-template/blob/main/independent-citations/independent_citations.ipynb)

## Run it

No packages to install, Python 3.9 or newer:

```bash
curl -O https://raw.githubusercontent.com/founden-bot/eb1a-niw-petition-template/main/independent-citations/independent_citations.py
python independent_citations.py 0000-0001-6187-6610 --csv citing.csv
```

Give an ORCID iD or an [OpenAlex](https://openalex.org) author id. The example is Jason Priem, who co-founded OurResearch, the non-profit behind OpenAlex, counted on 26 December 2026:

```
Jason R Priem: 47 papers, cited by 6421 different papers

       independent:   5961 papers (93%), 7021 citations
         co-author:    297 papers (5%), 513 citations
              self:      9 papers (0%), 17 citations
 no authors listed:    154 papers (2%), 177 citations
```

`citing.csv` lists every citing paper with its year, DOI, authors, the co-authors among them and how many of your papers it cites.

A paper that cites three of yours is one citing paper and three citations. The script gives both.

## Before you use the number

- **Check the profile first.** OpenAlex builds author profiles by machine. If yours holds someone else's papers, or some of yours sit in a second profile, the count is wrong. Compare the list at `openalex.org/<your author id>` with your own CV.
- **"Co-author" means at any time.** Someone who cited you in 2018 and first wrote with you in 2023 counts as a co-author here.
- **Same-lab colleagues you never published with** count as independent. No database can see that; you can.
- **It will not equal Google Scholar.** Scholar also counts theses, slides and web pages that OpenAlex does not list.
- Without a key, OpenAlex gives each network a small free daily allowance. A [free key](https://openalex.org/settings/api) in `OPENALEX_API_KEY` raises it tenfold.

## Why people need this number

- **Tenure and promotion files** often ask for self-citations to be listed apart.
- **US immigration petitions (EB-1A, EB-2 NIW, O-1A).** A citation guide for officers at USCIS's Nebraska Service Center, released under FOIA with the agency's [national interest waiver guidance](https://www.uscis.gov/sites/default/files/document/foia/National_Interest_Waiver_Adjudication_Guidance.pdf) (pp. 143 to 146), tells them to go through citing articles "mentally crossing out the ones that are 'self-citations' or 'group citations'". Of the 133 appeal decisions of 2026 that state a citation count, [56 raise self-citations or co-authors' citations](https://frontierresearch.co/eb1a-niw-citations/self-citations).

This is not legal advice.

## The same count without code

This script is by [Frontier](https://frontierresearch.co), which runs the count on a web page: [enter a name or ORCID iD](https://frontierresearch.co/check/citations), free, no account. It also makes a paid report ($49 once) that sets the count out as dated exhibits with the citing sentences, countries and field percentiles. A [sample](https://frontierresearch.co/eb1a-niw-citations/sample) is open to read. You do not need it to use this script.

## Licence

The code in this folder: [MIT](LICENSE). OpenAlex data: CC0.
