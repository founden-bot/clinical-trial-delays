# Clinical trial delays: which drug trials finish on time

> **Pre-JPM 2027 Update (2 Jan 2027, `PRED-CAT-27` + `PH23-CAT-27` + `PROSP-CAT-27`):** NewScience's [JPM 2027 Team Briefing Book ($149 one-time, free Vertex PDF/Excel sample)](https://newscience.ac/jpm-healthcare-conference-2027/briefing-book?utm_source=github&utm_medium=readme_network&utm_campaign=jpm2027) covers 267 companies, 156 announced talks, 50 audited presenter products, and empirical **Catalyst risk tiers** (FDA PDUFA Tier-1: prior terminated Phase 2/3 trial `87.5%` CRL PPV `p=0.0022` or FDAAA `>12m` overdue `66.7%` pooled PPV; Phase 2/3 readout Tier-1: prior terminated Phase 2/3 trial only `81.8%` blind TEST failure PPV, `N=380` zero-lookahead `PH23-CAT-27`, `p=0.049`; sealed T0 `PROSP-CAT-27` `N=120` doi:[10.5281/zenodo.25890282](https://doi.org/10.5281/zenodo.25890282)). Also available via [AWS Marketplace](https://aws.amazon.com/marketplace/pp/prodview-euaqlew3xlexg), 100/100 (A+) zero-auth MCP (`https://newscience.ac/api/mcp/jpm-2027`), and our [1-minute blinded audit](https://newscience.ac/validation?utm_source=github&utm_medium=readme_network&utm_campaign=jpm2027).

How often drug companies finish their Phase 2 and Phase 3 trials when they planned to. Counted by company and by kind of disease, from the official US trial registry. Open data as CSV.

- **JPM Week 2027 planning session (Sun, Jan 10, 1:00-1:20 pm PT):** [Register free on Luma](https://luma.com/mf0yqqii) or open the [self-guided workshop materials](https://github.com/founden-bot/jpm-healthcare-conference-2027/tree/main/workshop) (worksheet PDF, coverage CSV, 4-prompt ICS timer) to split overlapping talks and verify Q1 readout/FDA timing wording.
- **By company:** [`data/by-company.csv`](data/by-company.csv), or live at `https://newscience.ac/api/v1/trial-delays?by=company&format=csv`
- **By kind of disease:** [`data/by-disease.csv`](data/by-disease.csv), or live at `https://newscience.ac/api/v1/trial-delays?by=disease&format=csv`
- **One company, drug or trial:** `https://newscience.ac/api/v1/trial-delays?q=PFE`
- **On the web:** [newscience.ac/trial-delays](https://newscience.ac/trial-delays), with a page for each company and the dates of the trials it runs now
- **Your own companies:** [paste your tickers](https://newscience.ac/biotech-watchlist) and see which of their trials run late and what comes next, free and without an account
- **AI assistants:** an MCP server with this one tool, no key needed: `https://newscience.ac/api/mcp/trial-delays`
- [Researcher Pro](https://newscience.ac/pricing): every list whole as a file, and an email the same day an FDA or trial date moves. Free for 21 days without a card, then $49 a month

## The counts

<!-- counts:start -->
**Of 5,753 Phase 2 and 3 trials that companies planned in November 2022 to finish by Nov 2026, 23% finished on time, 46% ran late, 20% stopped early, and for 11% the record is no longer updated.**

Registry last read on December 28, 2026. The file by company holds the 615 companies that run three or more such trials now or had planned at least five: 3,600 of these plans. Smaller companies count in the total and in the kinds of disease.

### By kind of disease

| Kind of disease | Planned trials | On time | Late | Stopped early |
|---|---|---|---|---|
| Skin | 318 | 39% | 38% | 12% |
| Lungs and airways | 192 | 31% | 47% | 16% |
| Infections and vaccines | 525 | 30% | 35% | 20% |
| Diabetes, obesity and hormones | 243 | 28% | 43% | 18% |
| Eyes | 208 | 28% | 47% | 14% |
| Heart and blood vessels | 222 | 28% | 47% | 20% |
| Blood | 178 | 28% | 48% | 21% |
| Stomach, gut and liver | 249 | 25% | 45% | 23% |
| Bones, joints and muscles | 268 | 25% | 52% | 17% |
| Mental health | 171 | 22% | 53% | 20% |
| Brain and nerves | 538 | 22% | 49% | 24% |
| Kidneys, bladder and reproduction | 182 | 20% | 49% | 26% |
| Cancer | 2,321 | 16% | 47% | 22% |

### By company

Companies with 15 or more planned trials that kept at least four in five of those records up to date. The last column is what the same kinds of trials (same phase, same kind of disease) did at all companies.

| Company | Planned trials | On time | Late | Stopped early | Same kinds, all companies |
|---|---|---|---|---|---|
| [Daiichi Sankyo](https://newscience.ac/trial-delays/daiichi-sankyo) | 18 | 61% | 39% | 0% | 20% |
| [Vertex](https://newscience.ac/trial-delays/vertex) (VRTX) | 25 | 60% | 40% | 0% | 35% |
| [Novo Nordisk](https://newscience.ac/trial-delays/novo-nordisk) (NVO) | 43 | 49% | 49% | 2% | 30% |
| [Suzhou Zelgen Biopharmaceuticals](https://newscience.ac/trial-delays/suzhou-zelgen-biopharmaceuticals) | 19 | 47% | 16% | 21% | 25% |
| [Merck & Co. (MSD)](https://newscience.ac/trial-delays/merck-co-msd) (MRK) | 142 | 46% | 39% | 15% | 24% |
| [Innovent Biologics](https://newscience.ac/trial-delays/innovent-biologics) | 18 | 44% | 28% | 17% | 24% |
| [Moderna](https://newscience.ac/trial-delays/moderna) (MRNA) | 24 | 42% | 46% | 12% | 28% |
| [GSK](https://newscience.ac/trial-delays/gsk) | 70 | 41% | 46% | 13% | 28% |
| [Bayer](https://newscience.ac/trial-delays/bayer) | 29 | 41% | 48% | 10% | 22% |
| [Johnson & Johnson](https://newscience.ac/trial-delays/johnson-johnson) (JNJ) | 111 | 41% | 45% | 14% | 24% |
| [Boehringer Ingelheim](https://newscience.ac/trial-delays/boehringer-ingelheim) | 37 | 41% | 46% | 14% | 26% |
| [Eli Lilly](https://newscience.ac/trial-delays/eli-lilly) (LLY) | 62 | 39% | 50% | 11% | 28% |
| [BeOne Medicines (BeiGene)](https://newscience.ac/trial-delays/beone-medicines-beigene) (ONC) | 39 | 38% | 46% | 15% | 18% |
| [Astellas](https://newscience.ac/trial-delays/astellas) | 21 | 38% | 29% | 33% | 20% |
| [Ionis Pharmaceuticals](https://newscience.ac/trial-delays/ionis-pharmaceuticals) (IONS) | 22 | 36% | 59% | 5% | 27% |
| [BioNTech](https://newscience.ac/trial-delays/biontech) (BNTX) | 17 | 35% | 29% | 35% | 23% |
| [Incyte](https://newscience.ac/trial-delays/incyte) (INCY) | 46 | 35% | 33% | 33% | 23% |
| [Takeda](https://newscience.ac/trial-delays/takeda) (TAK) | 68 | 34% | 43% | 24% | 25% |
| [UCB](https://newscience.ac/trial-delays/ucb) | 34 | 32% | 53% | 15% | 27% |
| [Sanofi](https://newscience.ac/trial-delays/sanofi) (SNY) | 90 | 32% | 40% | 28% | 27% |
| [Pfizer](https://newscience.ac/trial-delays/pfizer) (PFE) | 94 | 32% | 37% | 31% | 25% |
| [Bristol Myers Squibb](https://newscience.ac/trial-delays/bristol-myers-squibb) (BMY) | 120 | 32% | 47% | 21% | 20% |
| [AstraZeneca](https://newscience.ac/trial-delays/astrazeneca) (AZN) | 163 | 31% | 52% | 17% | 24% |
| [Otsuka](https://newscience.ac/trial-delays/otsuka) | 22 | 27% | 50% | 23% | 24% |
| [Roche](https://newscience.ac/trial-delays/roche) (RHHBY) | 162 | 27% | 52% | 20% | 22% |
| [Novartis](https://newscience.ac/trial-delays/novartis) (NVS) | 161 | 27% | 41% | 32% | 23% |
| [Amgen](https://newscience.ac/trial-delays/amgen) (AMGN) | 32 | 25% | 50% | 25% | 26% |
| [Gilead Sciences](https://newscience.ac/trial-delays/gilead-sciences) (GILD) | 32 | 22% | 50% | 28% | 21% |
| [AbbVie](https://newscience.ac/trial-delays/abbvie) (ABBV) | 74 | 22% | 62% | 16% | 27% |
| [Seagen (Pfizer)](https://newscience.ac/trial-delays/seagen-pfizer) | 19 | 21% | 58% | 21% | 17% |
| [Hutchmed](https://newscience.ac/trial-delays/hutchmed) | 20 | 20% | 55% | 15% | 19% |
| [Eisai](https://newscience.ac/trial-delays/eisai) | 15 | 20% | 73% | 7% | 19% |
| [Biogen](https://newscience.ac/trial-delays/biogen) (BIIB) | 22 | 18% | 41% | 41% | 25% |
| [Regeneron](https://newscience.ac/trial-delays/regeneron) (REGN) | 36 | 14% | 64% | 22% | 22% |
| [Akeso](https://newscience.ac/trial-delays/akeso) | 36 | 8% | 81% | 11% | 18% |
<!-- counts:end -->

## How it was counted

Companies register a trial with the date they expect to measure the last patient for the main result (the "primary completion date"). The registry shows only the newest date. So we took the copy of 2 November 2022 published by Panagiotis Nikolaos Lalagkas (AACT clinical trial files, [doi:10.5281/zenodo.10058991](https://doi.org/10.5281/zenodo.10058991), CC BY 4.0), and compared it with today.

- **Which trials:** drug, vaccine, gene and cell therapy trials in Phase 2 or 3, led by a company, started since 2012 and running on 2 November 2022.
- **On time:** at most a month after the plan of November 2022, or earlier.
- **Late:** finished later, now planned later, or past its date without a new one.
- **Stopped early:** ended or called off. That can have many reasons, even that the drug worked, so it does not mean failed.
- **Not updated:** the company has not touched the record for two years.
- **Kind of disease:** AI sorted each trial by the disease and title the company gave. For cancer that was compared with the registry's own medical terms.

The plan of 2022 was often not a trial's first, so the delay since its start can be longer. A plan counts for the company that led the trial in 2022.

## Columns

| Column | Meaning |
|---|---|
| `running_trials` | Phase 2 and 3 trials the company runs now |
| `planned` | trials it planned in November 2022 to finish by the end of last month |
| `on_time`, `late_or_past_its_date`, `stopped_early`, `record_not_updated` | what became of them; the four add up to `planned` |
| `share_on_time_percent` | left empty below 10 planned trials, where one trial more or less would change it too much |
| `same_kinds_of_trials_on_time_percent` | the share at all companies for trials of the same phase and kind of disease |
| `median_months_moved` | months between the plan and the end, for the middle one of those that finished or still run |

## Cite it

NewScience (2026). Clinical trial delays: how often drug companies finish Phase 2 and 3 trials on time. Zenodo. https://doi.org/10.5281/zenodo.25686532 (the counts of 27 December 2026; this repository is updated every week).

## Use it

Free for any use, also commercial, when you name the source: NewScience, https://newscience.ac/trial-delays ([CC BY 4.0](LICENSE)). The trial records come from [ClinicalTrials.gov](https://clinicaltrials.gov). Not investment advice.

## JPM Healthcare Conference 2027 Peer Comparison & Trial Completion Shifts

Compare 3 to 15 competing biotech companies, stock tickers, or AI-designed clinical drugs side by side on live ClinicalTrials.gov primary completion date shifts, sponsor historical on-time rates, upcoming 2027 FDA PDUFA dates, and JPM 2027 presentation slots:

- **Interactive peer builder (Excel, CSV, PDF & live catalyst alerts):** [https://newscience.ac/diligence-brief](https://newscience.ac/diligence-brief)
- **12 curated JPM 2027 sector peer slates (Big Pharma, FDA Catalysts, AI Drug Discovery, Obesity/GLP-1, Gene Editing, Oncology/ADCs, Immunology, Rare Disease, Neurology/CNS, Radiopharma, Mid-Cap Biotech, RNA/siRNA):** [GitHub Releases](https://github.com/founden-bot/jpm-healthcare-conference-2027/releases)
- **Citable open dataset (CC BY 4.0, 358 NCT shifts & 82 biotech funds):** [Zenodo DOI 10.5281/zenodo.25732663](https://doi.org/10.5281/zenodo.25732663)
- **Institutional Biotech Event Data Feed & AWS Marketplace:** [https://newscience.ac/biotech-event-data](https://newscience.ac/biotech-event-data) | [AWS Marketplace](https://aws.amazon.com/marketplace/pp/prodview-rtsgilmsydihm)
