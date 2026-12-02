<picture>
  <source media="(prefers-color-scheme: dark) and (max-width: 600px)" srcset=".github/assets/index-header-narrow-dark.svg">
  <source media="(prefers-color-scheme: light) and (max-width: 600px)" srcset=".github/assets/index-header-narrow-light.svg">
  <source media="(prefers-color-scheme: dark)" srcset=".github/assets/index-header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset=".github/assets/index-header-light.svg">
  <img alt="The Global AI Depth Index. Automaton Quarterly." src=".github/assets/index-header-light.png" width="100%">
</picture>

<br>

**The countries with the most AI users are not the ones that use AI most deeply.** The Global AI Depth Index measures the difference. It scores all 195 of the world's economies on how deeply their people, firms, and states use and build AI, and ranks the 171 for which at least three-quarters of the evidence is measured. How many people use generative AI carries less than a tenth of the weight. The rest goes to how intensely people use frontier AI tools, how many build with them, what the state has laid down beneath them, and where the most capable AI is built.

The index is published every quarter in [Automaton Quarterly](https://autmtn.com/quarterly/2026-q4/). This repository holds each issue's data and its method as published, for anyone to cite, check, and use.

**Latest issue:** Q4 2026, December 2026, methodology version 1.0 · [Read the report](https://autmtn.com/quarterly/2026-q4/) · [PDF](https://autmtn.com/quarterly/2026-q4/automaton-quarterly-2026-q4.pdf) · [Data](data/2026-q4/) · [Method](methodology/2026-q4.md)

## The results

The United States leads alone and China stands second. Below them the places are close: every rank is published with its range, the places it moves through across 5,000 simulations of the weights, the data, and the estimates, and below the United States every pair of neighbouring ranges overlaps. A difference of a few places is not a finding.

**The first ten**

| Rank | Economy | Score | Range |
|---:|:---|---:|:---:|
| 1 | United States | 82.2 | 1 to 1 |
| 2 | China † | 68.8 | 2 to 3 |
| 3 | Singapore | 61.4 | 2 to 4 |
| 4 | South Korea | 58.2 | 3 to 5 |
| 5 | UAE | 54.7 | 5 to 10 |
| 6 | France † | 54.2 | 5 to 12 |
| 7 | Switzerland | 53.7 | 5 to 12 |
| 8 | United Kingdom | 53.4 | 6 to 12 |
| 9 | Netherlands † | 53.4 | 5 to 13 |
| 10 | Canada | 53.3 | 6 to 12 |

**The Gulf and Southeast Asia,** the two regions this issue covers in depth, measured with exactly the instruments, reference points, and weights used for every other country.

| Rank | Economy | Score | Range |
|---:|:---|---:|:---:|
| 3 | Singapore | 61.4 | 2 to 4 |
| 5 | UAE | 54.7 | 5 to 10 |
| 35 | Saudi Arabia | 38.8 | 26 to 39 |
| 40 | Qatar | 36.7 | 35 to 47 |
| 45 | Malaysia | 35.6 | 38 to 51 |
| 53 | Bahrain † | 33.8 | 45 to 63 |
| 54 | Vietnam † | 33.7 | 46 to 61 |
| 62 | Oman | 31.7 | 57 to 67 |
| 64 | Thailand | 31.1 | 56 to 79 |
| 67 | Brunei † | 30.9 | 55 to 79 |
| 75 | Kuwait | 29.7 | 70 to 81 |
| 77 | Indonesia | 29.5 | 66 to 86 |
| 78 | Philippines | 29.3 | 68 to 87 |
| 136 | Laos | 17.8 | 134 to 140 |
| 139 | Timor-Leste † | 17.2 | 130 to 159 |
| 143 | Cambodia | 16.8 | 130 to 156 |
| 148 | Myanmar | 16.1 | 142 to 150 |

Scores run from 0 to 100. † Partly estimated: at least one input is estimated or derived from a related measured source, and the share measured directly leaves it out. The full ranking of 171 economies, and the provisional scores of the 24 that are scored but not ranked, are in [`scores.csv`](data/2026-q4/scores.csv).

## What it measures

Five pillars. Four are measured per person and carry 60% of the weight; they are combined so that strength in one cannot fully offset weakness in another. Frontier, measured in absolute terms, carries 40%.

| Pillar | Weight | What it measures |
|:---|---:|:---|
| Reach | 9.23% | The share of working-age people who use generative AI |
| Intensity | 18.46% | How much people use frontier AI assistants, per person |
| Builders | 18.46% | The developer and research base, and the AI companies it builds, per person |
| Foundations | 13.85% | Digital government, readiness, skills, data, regulation, web content in the languages people speak, and computing infrastructure, per resident |
| Frontier | 40% | Where the most advanced AI is built and commanded: models, chips, the hardware supply chain, and compute |

The 22 indicators, their publishers, the ranking rule, the treatment of missing values, and the limits of the evidence are set out in the [method](methodology/2026-q4.md), as the issue publishes it.

## The data

Each issue has its own folder under [`data/`](data/), and a published issue is never rewritten except to correct it.

| File | One row per | Holds |
|:---|:---|:---|
| [`scores.csv`](data/2026-q4/scores.csv) | economy (195) | Score, rank, rank and score ranges, the per-person and Frontier views, coverage, and estimate flags |
| [`pillars.csv`](data/2026-q4/pillars.csv) | economy and pillar (975) | The five pillar scores and ranks, with each pillar's weight |
| [`estimated_inputs.csv`](data/2026-q4/estimated_inputs.csv) | estimated input (54) | Which inputs are estimated or derived for each economy, and how; no input values |
| [`peer_comparison.csv`](data/2026-q4/peer_comparison.csv) | ranked economy with a GDP figure (165) | Distance from the peer line, with its range |
| [`peers.csv`](data/2026-q4/peers.csv) | economy and peer (825) | The peers the report names for each economy |
| [`datapackage.json`](data/2026-q4/datapackage.json) | | A [Frictionless](https://specs.frictionlessdata.io/) data package: every field, its type, and its unit, with the licence and sources |
| [`index.json`](data/2026-q4/index.json) | | The issue's published data file, byte for byte as served at [autmtn.com](https://autmtn.com/quarterly/2026-q4/assets/index.json), with the method's metadata |

The tables are UTF-8 CSV with a header row, one economy per ISO 3166-1 code (alpha-3 and alpha-2), names in English as the report writes them, and an empty cell for a value that does not apply. Namibia's alpha-2 code is `NA`: read the files with the empty string as the only missing value.

```python
import pandas as pd

url = "https://raw.githubusercontent.com/automaton-research/automaton-index/main/data/2026-q4/scores.csv"
scores = pd.read_csv(url, keep_default_na=False, na_values=[""])
```

```r
library(readr)

url <- "https://raw.githubusercontent.com/automaton-research/automaton-index/main/data/2026-q4/scores.csv"
scores <- read_csv(url, na = "")
```

The data are scores, ranks, and ranges. The values of the individual indicators are not published, and the indicator weights, reference points, and code are not part of the release. The data behind every figure in the report is served beside it, at [`charts.json`](https://autmtn.com/quarterly/2026-q4/assets/charts.json).

## How to cite

> Automaton (2026). The Global AI Depth Index, Q4 2026, methodology version 1.0. Automaton Quarterly. https://autmtn.com/quarterly/2026-q4

Please cite the report, at the link above, rather than this repository. [`CITATION.cff`](CITATION.cff) gives the same citation to GitHub's "Cite this repository" button and to reference managers.

```bibtex
@techreport{automaton2026depth,
  author      = {{Automaton}},
  title       = {The Global AI Depth Index, Q4 2026, methodology version 1.0},
  institution = {Automaton},
  type        = {Automaton Quarterly},
  year        = {2026},
  month       = dec,
  url         = {https://autmtn.com/quarterly/2026-q4}
}
```

## Licence and attribution

The data, the method, and the text here carry the issue's own licence:

> © 2026 Automaton. Licensed under Creative Commons Attribution-NoDerivatives 4.0 International (CC BY-ND 4.0), https://creativecommons.org/licenses/by-nd/4.0/: it may be shared unchanged, for any purpose, with the citation below. News organisations may also redraw its figures and tables in their own style, and translate them, provided the numbers are unchanged and the citation is given. Third-party material quoted in the report remains its owners'.

The citation is the one above, and the full terms are in [LICENSE](LICENSE).

The index rests on the published data of Microsoft, Anthropic, OpenAI, GitHub, OpenAlex, Epoch AI, OpenRouter, Hugging Face, TOP500, the United Nations, the World Bank, UNESCO, Oxford Insights, Common Crawl, Unicode, and others. Source values are transformed: rescaled to 0 to 100 against fixed reference points, converted to ranks where a source publishes ranks, estimated where marked, and combined into pillar and index scores. [ATTRIBUTION.md](ATTRIBUTION.md) lists every source, the licence it publishes under, the attribution it asks for in its own words, and where it enters the data; [NOTICE](NOTICE) carries the notices that travel with any copy. The organisations listed there supplied data, not conclusions. They do not endorse the index, its rankings, or any interpretation of them; the analysis is Automaton's own.

## Corrections

Write to [research@autmtn.com](mailto:research@autmtn.com) with any error you find in the data or the method. A published issue is corrected in place: the data in this repository and on the site are fixed together, the fix is released as a new version of that issue, recorded in [CHANGELOG.md](CHANGELOG.md), and named in the next issue. Where a reader found the error, the issue carries a dated note saying what changed, from what, to what, and why. A correction never changes the method.

## In 42 languages

Every issue is published in full in each of these languages, each edition with its own text and PDF. The numbers are the same in all of them.

[English](https://autmtn.com/quarterly/2026-q4/) · [العربية](https://autmtn.com/quarterly/2026-q4/ar/) · [Bahasa Indonesia](https://autmtn.com/quarterly/2026-q4/id/) · [Bahasa Melayu](https://autmtn.com/quarterly/2026-q4/ms/) · [Bosanski](https://autmtn.com/quarterly/2026-q4/bs/) · [Crnogorski](https://autmtn.com/quarterly/2026-q4/cnr/) · [Čeština](https://autmtn.com/quarterly/2026-q4/cs/) · [Deutsch](https://autmtn.com/quarterly/2026-q4/de/) · [Español](https://autmtn.com/quarterly/2026-q4/es/) · [Filipino](https://autmtn.com/quarterly/2026-q4/fil/) · [Français](https://autmtn.com/quarterly/2026-q4/fr/) · [Italiano](https://autmtn.com/quarterly/2026-q4/it/) · [Magyar](https://autmtn.com/quarterly/2026-q4/hu/) · [Nederlands](https://autmtn.com/quarterly/2026-q4/nl/) · [Oʻzbekcha](https://autmtn.com/quarterly/2026-q4/uz/) · [Polski](https://autmtn.com/quarterly/2026-q4/pl/) · [Português](https://autmtn.com/quarterly/2026-q4/pt/) · [Română](https://autmtn.com/quarterly/2026-q4/ro/) · [Shqip](https://autmtn.com/quarterly/2026-q4/sq/) · [Svenska](https://autmtn.com/quarterly/2026-q4/sv/) · [Tiếng Việt](https://autmtn.com/quarterly/2026-q4/vi/) · [Türkçe](https://autmtn.com/quarterly/2026-q4/tr/) · [Ελληνικά](https://autmtn.com/quarterly/2026-q4/el/) · [Български](https://autmtn.com/quarterly/2026-q4/bg/) · [Қазақша](https://autmtn.com/quarterly/2026-q4/kk/) · [Кыргызча](https://autmtn.com/quarterly/2026-q4/ky/) · [Македонски](https://autmtn.com/quarterly/2026-q4/mk/) · [Русский](https://autmtn.com/quarterly/2026-q4/ru/) · [Српски](https://autmtn.com/quarterly/2026-q4/sr/) · [Українська](https://autmtn.com/quarterly/2026-q4/uk/) · [Հայերեն](https://autmtn.com/quarterly/2026-q4/hy/) · [اردو](https://autmtn.com/quarterly/2026-q4/ur/) · [हिन्दी](https://autmtn.com/quarterly/2026-q4/hi/) · [বাংলা](https://autmtn.com/quarterly/2026-q4/bn/) · [தமிழ்](https://autmtn.com/quarterly/2026-q4/ta/) · [සිංහල](https://autmtn.com/quarterly/2026-q4/si/) · [ไทย](https://autmtn.com/quarterly/2026-q4/th/) · [ខ្មែរ](https://autmtn.com/quarterly/2026-q4/km/) · [한국어](https://autmtn.com/quarterly/2026-q4/ko/) · [日本語](https://autmtn.com/quarterly/2026-q4/ja/) · [简体中文](https://autmtn.com/quarterly/2026-q4/zh-hans/) · [繁體中文](https://autmtn.com/quarterly/2026-q4/zh-hant/)

## About

The Global AI Depth Index is produced independently by [Automaton](https://autmtn.com). It is not commissioned or funded by any government, company, or other institution, and every country is scored from public data by the same fixed rules.

Data and method: [research@autmtn.com](mailto:research@autmtn.com). Press: [press@autmtn.com](mailto:press@autmtn.com). Everything else: [engage@autmtn.com](mailto:engage@autmtn.com).
