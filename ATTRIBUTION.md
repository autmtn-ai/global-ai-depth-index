# Attribution

The Global AI Depth Index is compiled from the published data of more than twenty organisations. This file names each of them, the licence or terms under which each publishes, the attribution each asks for in its own words, and where its data enters the files in this repository.

It has three parts. The first is the statement that travels with the data, copied word for word from the `metadata.rights` block of the issue's published `index.json`. The second is a source-by-source register, with links to each publisher's own terms. The third sets out what those terms ask of anyone who uses this release.

## 1. As published with the data

> © 2026 Automaton. Licensed under Creative Commons Attribution-NoDerivatives 4.0 International (CC BY-ND 4.0), https://creativecommons.org/licenses/by-nd/4.0/: it may be shared unchanged, for any purpose, with the citation below. News organisations may also redraw its figures and tables in their own style, and translate them, provided the numbers are unchanged and the citation is given. Third-party material quoted in the report remains its owners'.
>
> Automaton (2026). The Global AI Depth Index, Q4 2026, methodology version 1.0. Automaton Quarterly. https://autmtn.com/quarterly/2026-q4/
>
> Source values are transformed: rescaled to 0 to 100 against fixed reference points, converted to ranks where a source publishes ranks, estimated where marked, and combined into pillar and index scores.
>
> - Oxford Insights, Government AI Readiness Index 2025. Used as an input; its values are not published in these files.
> - Source: Adapted from UNESCO Institute for Statistics (UIS), https://api.uis.unesco.org/api/public/data/indicators?indicator=FOSGP.5T8.F500600700, extracted 20 November 2026. Used as an input; its values are not published in these files.
> - Contains data from OpenAI Signals v3.0 (OpenAI, 26 October 2026), licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/). Ranks converted to normal scores.
> - Contains data from the Anthropic Economic Index (Anthropic, release of 26 June 2026), released under CC BY. Values transformed.
> - Microsoft AI Diffusion Report data (Misra et al. 2025, arXiv 2511.02781), MIT License: Copyright (c) [2026] [Microsoft]. Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions: The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software. THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
> - World Bank, World Development Indicators, licensed under CC BY 4.0. Values transformed.
> - Epoch AI, Data on AI models and Data on AI chip sales (accessed 20 November 2026), licensed under CC BY 4.0.
> - Source: OpenRouter (openrouter.ai/rankings), as of 19 November 2026. Licensed under CC BY 4.0. Weekly token shares by model author over thirteen weeks, and the thirty-day model leaderboard, aggregated by the author's headquarters country.
> - Hugging Face Hub API (huggingface.co), model download counts over the trailing thirty days, read 20 November 2026; aggregated by developer country.
> - China Internet Network Information Center (CNNIC), Report on the Development of Generative AI Applications (2026), 29 September 2026. Official national statistic.
> - Hurun Research Institute, Hurun Global Unicorn Index 2026 (25 June 2026). Used as an input; its values are not published in these files.
> - GitHub Innovation Graph (v1.0.12), CC0 1.0.
> - OpenAlex, CC0.
> - UN E-Government Survey 2024 © 2024 by United Nations.
> - TOP500, November 2026 list (top500.org).
> - Common Crawl (CC-MAIN-2026-43) language statistics; Unicode CLDR, Copyright © 1991-2026 Unicode, Inc., under the Unicode License V3.
> - Emerging Technology Observatory (CSET), chip supply-chain explorer data, August 2026 update, and CSET, The Semiconductor Supply Chain (2021); with TechInsights, SIA and WSTS (via ETO), TrendForce, Counterpoint Research, and the 2022 annual reports of Infineon, NXP, and STMicroelectronics, converted at the European Central Bank's euro reference rate. Shares used inside a derived score.
> - ITHome, Kaiyuanshe China open-source report 2025. A published count used to scale China's developer measure.
> - Operational data-centre capacity, used to estimate AI compute where chip arrivals are not reported: Knight Frank, Data Centre Atlas 2026; MUFG, Europe data-centre market (July 2026); Cushman & Wakefield (Netherlands, September 2026); Bitkom; Eurobuild CEE; AziendaBanca; Renewable Energy Magazine; Taipei Times; and BMI, as reported by TechNode.
>
> Dealroom.co, Hurun, Artificial Analysis, Oxford Insights, and UNESCO UIS values are used in the analysis only. Their raw values and indicator scores are not included in these files; only their contribution inside the pillar and composite scores is published.

The Microsoft notice above is the MIT License in full. It and the Unicode notice are also reproduced in [NOTICE](NOTICE).

## 2. Source by source

What each column means. **Licence** is the licence or terms as the publisher names them, read at the address given on the date given. **Attribution asked** quotes the publisher's own words; where a publisher asks for nothing, it says so. **Enters** names the pillar the source feeds; every pillar feeds `score`, `rank`, and the ranges in `scores.csv`, and its own rows in `pillars.csv`. No source's raw values appear in this repository except where stated.

### Summary

| Source | Licence as stated | Enters |
|---|---|---|
| Microsoft, AI Diffusion Report data | MIT License | Reach |
| CNNIC, official statistic | None stated; official national statistic | Reach (China) |
| Anthropic, Economic Index | CC BY (data); MIT (code) | Intensity |
| OpenAI, Signals v3.0 | CC BY 4.0 | Intensity |
| GitHub, Innovation Graph | CC0 1.0 | Builders |
| OpenAlex | CC0 | Builders |
| Dealroom.co, AI unicorns | Dealroom.co Terms and Conditions | Builders, Frontier |
| Hurun Research Institute, Global Unicorn Index 2026 | None stated | Builders, Frontier |
| ITHome, Kaiyuanshe China open-source report 2025 | None stated | Builders (China) |
| UN DESA, E-Government Survey 2024 | UN E-Government Knowledgebase terms | Foundations |
| TOP500, November 2026 list | None stated; copyright notice | Foundations |
| World Bank, World Development Indicators | CC BY 4.0 | Foundations; every per-person measure; peer comparison |
| Oxford Insights, Government AI Readiness Index 2025 | CC BY-SA 4.0 | Foundations |
| UNESCO Institute for Statistics | CC BY-SA 4.0 | Foundations |
| Common Crawl, language statistics | Common Crawl Terms of Use; statistics repository Apache 2.0 | Foundations |
| Unicode CLDR | Unicode License V3 | Foundations |
| Epoch AI, AI models and AI chip sales | CC BY 4.0 | Frontier |
| Artificial Analysis, model leaderboard | Artificial Analysis Terms of Use | Frontier |
| OpenRouter, rankings | CC BY 4.0 | Frontier |
| Hugging Face, Hub model API | Hugging Face Terms of Service | Frontier |
| CSET and the Emerging Technology Observatory | None stated | Frontier |
| TechInsights | None stated | Frontier |
| SIA and WSTS, via ETO | None stated | Frontier |
| TrendForce | None stated | Frontier |
| Counterpoint Research | None stated | Frontier |
| Infineon, NXP, and STMicroelectronics, 2022 filings | Public filings | Frontier |
| European Central Bank, euro reference rate | ECB statistics | Frontier |
| Operational data-centre capacity, published per country | None stated | Frontier (16 economies) |

### Reach

**Microsoft. AI Diffusion Report data, Q2 2026 update.**
Data: https://github.com/microsoft/ai-diffusion-report/blob/main/data/AI_Diffusion_Q22026_Update.csv
Licence: MIT License, read at https://github.com/microsoft/ai-diffusion-report/blob/main/LICENSE.md on 2 December 2026. Copyright line as written there: "Copyright (c) [2026] [Microsoft]".
Attribution asked: "The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software." The README adds: "To cite this work and for full methodological details, see the technical papers: Misra, A., Wang, J., McCullers, S., White, K., & Lavista Ferres, J. (2025). Measuring AI Diffusion: A Population-Normalized Metric for Tracking Global AI Usage. arXiv. https://doi.org/10.48550/arXiv.2511.02781".
Enters: Reach (the share of 15- to 64-year-olds using generative AI). Its values are transformed and not published here; the notice is in [NOTICE](NOTICE) in full.

**China Internet Network Information Center (CNNIC). Report on the Development of Generative AI Applications (2026), 29 September 2026.**
As reported by Xinhua: https://www.xinhuanet.com/20260929/40258c3794684c20ae7867909cdec2ce/c.html
Licence: none stated; an official national statistic, quoted with its source.
Enters: Reach for China, where the global services are unavailable, and the anchor of China's usage-intensity bridge.

### Intensity

**Anthropic. Anthropic Economic Index, release of 26 June 2026.**
Data: https://huggingface.co/datasets/Anthropic/EconomicIndex/tree/main/release_2026_06_26/data
Licence: the dataset card reads "Data released under CC-BY, code released under MIT License." (no CC BY version given); the card's metadata tag reads `mit`. Read at https://huggingface.co/datasets/Anthropic/EconomicIndex on 2 December 2026.
Attribution asked: credit and an indication of changes, as CC BY requires. The card gives a citation for each release; for this release: Massenkoff, Lyubich, Sacher, Hitzig, Zhang, Heller, and McCrory, "Anthropic Economic Index report: Cadences", 26 June 2026, https://www.anthropic.com/research/economic-index-june-2026-report.
Enters: Intensity, through the usage-intensity score, the index's own derivation from both labs' data, which neither lab has reviewed or endorsed.

**OpenAI. OpenAI Signals v3.0, 26 October 2026.**
Data: https://openai.com/signals/data-download/
Licence: "All Signals data is licensed for use under the Creative Commons CC BY 4.0 license", read at https://openai.com/signals/data-download/ on 2 December 2026. The data's README (version 3.0) reads: "The usage of OpenAI Signals data is covered by the Creative Commons Attribution 4.0 International license."
Attribution asked: "please cite our work with the following suggested citation": OpenAI (2026), OpenAI Signals v3.0, https://openai.com/signals/data-download/ (data download and methodology).
Enters: Intensity, as above. Ranks converted to normal scores.

### Builders

**GitHub. GitHub Innovation Graph, version 1.0.12, 27 October 2026.**
Data: https://github.com/github/innovationgraph/tree/main/data
Licence: Creative Commons CC0 1.0 Universal, read at https://github.com/github/innovationgraph/blob/main/LICENSE.md on 2 December 2026.
Attribution asked: none required. CITATION.cff: "If you use this dataset, please cite it as below": GitHub, GitHub Innovation Graph, version 1.0.12, released 2026-10-27, https://github.com/github/innovationgraph.
Enters: Builders (developers per million and git pushes per developer).

**OpenAlex.**
Data: https://api.openalex.org (AI publications by country, 2025)
Licence: "Every record is released under a CC0 public-domain license", read at https://help.openalex.org/hc/en-us/articles/24397762024087-Pricing on 2 December 2026.
Attribution asked: "Attribution is welcome but not required", with the suggested line "Data from OpenAlex (openalex.org), CC0", and the citation Priem, J., Piwowar, H., & Orr, R. (2022). OpenAlex: A fully-open index of scholarly works, authors, venues, institutions, and concepts. ArXiv. https://arxiv.org/abs/2205.01833 (https://help.openalex.org/how-to/citing-openalex).
Enters: Builders (AI publications per million).

**Dealroom.co. AI unicorns, November 2026.**
Page: https://dealroom.co/unicorns/ai/
Terms: Dealroom.co Terms and Conditions, https://dealroom.co/terms-and-conditions, last updated October 2026, read 20 November 2026. Page footer: "© 2026 Dealroom.co. All rights reserved. Data: Dealroom, November 2026."
Attribution asked: "you must attribute the data to Dealroom.co (for example, "Source: Dealroom.co") and state that the use and interpretation of the data, and any conclusions or advice drawn from it, are your sole responsibility." (Art. 17.6)
Enters: Builders (AI unicorns per 10 million) and Frontier (AI unicorns), as factual counts used in the analysis. No Dealroom value or indicator score is in this repository. Part 3 states that the analysis is Automaton's own.

**Hurun Research Institute. Hurun Global Unicorn Index 2026, 25 June 2026.**
Page: https://www.hurun.net/en-us/info/detail?num=N5C7D1KGTE8G
Licence: none stated.
Enters: Builders and Frontier (AI unicorns, the larger of Dealroom's and Hurun's count for each country), as factual counts used in the analysis. No Hurun value is in this repository.

**ITHome. Kaiyuanshe China open-source report 2025.**
Page: https://www.ithome.com/0/968/251.htm
Licence: none stated; a published count, quoted with its source.
Enters: Builders for China, as the published count of domestic developer platforms that scales the developer measure, marked as a proxy.

### Foundations

**UN DESA. E-Government Development Index, UN E-Government Survey 2024.**
Data: https://publicadministration.un.org/egovkb/en-us/Data-Center
Terms: the UN E-Government Knowledgebase FAQ, https://publicadministration.un.org/egovkb/en-us/FAQ, read 2 December 2026, which refers to the United Nations Terms of Use (https://www.un.org/en/about-us/terms-of-use, read 20 November 2026) and Copyright (https://www.un.org/en/about-us/copyright).
Attribution asked: "All the Survey data found in the UN E-Government Knowledge DataBase page (...) may be used if properly referenced to the official source (example, UN E-Government Survey © 2022 by United Nations) and the United Nations Terms of Use and Copyright are followed." For this edition: "UN E-Government Survey 2024 © 2024 by United Nations".
Enters: Foundations (e-government index).

**TOP500. November 2026 list.**
Data: https://www.top500.org/lists/top500/list/2026/11/
Licence: none stated. Notice on every page: "Copyright 1993-2026 TOP500.org (c)" (https://www.top500.org/imprint/, read 2 December 2026). The project page invites users to "create additional sublists and statistics out of the TOP500 database on your own" (https://www.top500.org/project/introduction/).
Attribution asked: none stated. Credited as "TOP500, November 2026 list (top500.org)".
Enters: Foundations (TOP500 performance per million).

**World Bank. World Development Indicators.**
Series: secure internet servers per million (IT.NET.SECR.P6, from Netcraft's Secure Server Survey), population (SP.POP.TOTL), and GDP per capita in current US dollars (NY.GDP.PCAP.CD).
Licence: Creative Commons Attribution 4.0 International, with mandatory dispute-resolution terms, read at https://datacatalog.worldbank.org/public-licenses on 2 December 2026. Each series' metadata reads "License_Type: CC BY-4.0".
Attribution asked: "Users are only obligated to give appropriate credit (attribution) and indicate if they have made any changes, including translations."
Enters: Foundations (secure servers per million); the population that every per-person measure divides by; and the peer line. GDP per capita is the one third-party value this repository republishes unchanged, in `gdp_per_capita_usd` of `peer_comparison.csv` and in `index.json`. That column remains the World Bank's, under CC BY 4.0, and is not covered by Automaton's licence.

**Oxford Insights. Government AI Readiness Index 2025, official release, January 2026.**
Page: https://oxfordinsights.com/ai-readiness/government-ai-readiness-index-2025/
Licence: the report's acknowledgements page reads "This work is licensed under a Creative Commons Attribution-ShareAlike 4.0 International License. © 2026 Oxford Insights" (read 20 November 2026 in the copy held by the National Assembly Library of Korea, https://nsp.nanet.go.kr/nsp-data/plan/doc/20260223/202602231041504921.pdf). The official page's footer reads "© 2026 Oxford Insights. All rights reserved."
Attribution asked: as CC BY-SA 4.0 requires: credit Oxford Insights, keep the copyright notice, name and link the licence (https://creativecommons.org/licenses/by-sa/4.0/), and indicate changes.
Enters: Foundations (human capital, regulatory compliance, and public data quality), as an input only. No Oxford Insights value or indicator score is in this repository.

**UNESCO Institute for Statistics (UIS). Share of tertiary graduates in STEM programmes.**
Data: https://api.uis.unesco.org/api/public/data/indicators?indicator=FOSGP.5T8.F500600700, extracted 20 November 2026.
Licence: "The work of the UIS is licensed under the Creative Commons Attribution-ShareAlike 4.0 International license.", read at https://databrowser.uis.unesco.org/terms-and-conditions on 2 December 2026.
Attribution asked: "In using UIS data you must give appropriate credit to the UIS using the following format: Source: (If appropriate "Adapted from") UNESCO Institute for Statistics (UIS), complete URL, date of extraction." In full, for this release, as part 1 gives it: Source: Adapted from UNESCO Institute for Statistics (UIS), https://api.uis.unesco.org/api/public/data/indicators?indicator=FOSGP.5T8.F500600700, extracted 20 November 2026. The terms add: "The User may not claim any affiliation with the UIS Data Browser."
Enters: Foundations (STEM share of graduates), as an input only. No UIS value or indicator score is in this repository.

**Common Crawl. Language statistics, crawl CC-MAIN-2026-43.**
Data: https://commoncrawl.github.io/cc-crawl-statistics/plots/languages.csv
Terms: Common Crawl Terms of Use, last updated 7 March 2024, https://commoncrawl.org/terms-of-use; the statistics are published from https://github.com/commoncrawl/cc-crawl-statistics under the Apache License 2.0. Read 2 December 2026.
Attribution asked: none stated. Credited as "Common Crawl (CC-MAIN-2026-43) language statistics".
Enters: Foundations (web pages per speaker in the languages spoken), with Unicode CLDR.

**Unicode CLDR. Territory-language population data.**
Data: https://github.com/unicode-org/cldr
Licence: Unicode License V3, read at https://www.unicode.org/license.txt on 2 December 2026.
Attribution asked: "provided that either (a) this copyright and permission notice appear with all copies of the Data Files or Software, or (b) this copyright and permission notice appear in associated Documentation." The notice is reproduced in [NOTICE](NOTICE).
Enters: Foundations (the speakers each language's web pages are divided by).

### Frontier

**Epoch AI. Data on AI models (notable and large-scale models) and Data on AI chip sales (by chip and by destination).**
Data: https://epoch.ai/data/ai-models and https://epoch.ai/data/ai-chip-sales
Licence: "free to use, distribute, and reproduce provided the source and authors are credited under the Creative Commons Attribution license", linked to https://creativecommons.org/licenses/by/4.0/; read on both pages on 2 December 2026.
Attribution asked: "Epoch AI, 'Data on AI models'. Published online at epoch.ai. Retrieved from 'https://epoch.ai/data/ai-models' [online resource]. Accessed 20 Nov 2026." and "Epoch AI, 'Data on AI chip sales'. Published online at epoch.ai. Retrieved from 'https://epoch.ai/data/ai-chip-sales' [online resource]. Accessed 20 Nov 2026."
Enters: Frontier (notable and large-scale models; the share of AI-accelerator compute a country's firms design; AI compute arrived).

**Artificial Analysis. Model leaderboard, November 2026.**
Page: https://artificialanalysis.ai/leaderboards/models
Terms: Artificial Analysis Website Terms of Use, https://artificialanalysis.ai/terms-of-use, read 20 November 2026.
Attribution asked: "All copyright and other proprietary notices on the Site (or on any content displayed on the Site) must be retained on all copies thereof." (s.2.2)
Enters: Frontier (model families in the top 50 by capability), as factual counts used in the analysis. No Artificial Analysis value is in this repository.

**OpenRouter. Rankings: market share by model author, and the thirty-day model leaderboard, as of 19 November 2026.**
Page: https://openrouter.ai/rankings
Licence: "Rankings data by OpenRouter is licensed under CC BY 4.0. Reuse and republish it with attribution.", read on the rankings page on 2 December 2026.
Attribution asked: as above. Credited as "Source: OpenRouter (openrouter.ai/rankings), as of 19 November 2026. Licensed under CC BY 4.0."
Enters: Frontier (the use of a country's models).

**Hugging Face. Hub model API, download counts over the trailing thirty days, read 20 November 2026.**
Data: https://huggingface.co/api/models
Terms: Hugging Face Terms of Service, https://huggingface.co/terms-of-service, read 2 December 2026; no clause addresses Hub statistics.
Attribution asked: none stated. Credited as "Hugging Face Hub API (huggingface.co)". Aggregated by developer country; model-level counts are not published.
Enters: Frontier (the use of a country's models).

**CSET. The Semiconductor Supply Chain (2021); Emerging Technology Observatory, chip supply-chain explorer data, August 2026 update.**
Pages: https://cset.georgetown.edu/publication/the-semiconductor-supply-chain/ and https://github.com/georgetown-cset/eto-chip-explorer/blob/main/data/provision.csv
Licence: none stated on the pages read (20 November 2026).
Enters: Frontier (the share of the hardware supply chain held), as shares inside a derived score.

**TechInsights.** Process-node analyses for leading-edge fabrication, https://www.techinsights.com/blog/smic-n3-confirmed-kirin-9030-analysis-reveals-how-close-smic-5nm, and 2025 equipment sales as analysed by CSET for ETO. Licence: none stated. Enters: Frontier, as tiers and shares inside a derived score.

**SIA and WSTS.** Chip sales by firm headquarters, 2022, as reported through ETO. Licence: none stated. Enters: Frontier, as shares inside a derived score.

**TrendForce.** Top ten outsourced assembly and test firms by revenue, 2024, https://www.trendforce.com/presscenter/news/20250513-12577.html, and DRAM revenue shares by firm, Q2 2026, as reported by EE Times Japan, https://eetimes.itmedia.co.jp/ee/articles/2609/11/news083.html. Licence: none stated. Enters: Frontier, as shares inside a derived score.

**Counterpoint Research.** Global DRAM and HBM market share, Q2 2026, https://counterpointresearch.com/en/insights/global-dram-and-hbm-market-share. Licence: none stated. Enters: Frontier, as shares inside a derived score.

**Infineon Technologies, NXP Semiconductors, and STMicroelectronics.** 2022 revenue from the Infineon Annual Report 2022 (https://www.infineon.com/assets/row/public/documents/corporate/investors/annual-reports/2022/infineon-annual-report-report-v12-00-en.pdf), the NXP Form 10-K for 2022 (https://www.nxp.com/docs/en/supporting-information/2022-FORM-10-K.pdf), and the STMicroelectronics Form 20-F for 2022 (https://www.sec.gov/cgi-bin/browse-edgar?action=getcompany&CIK=0000932787&type=20-F). Public filings. Enters: Frontier, as an allocation key inside a derived score.

**European Central Bank.** Euro reference exchange rate, US dollar, annual average, 2022, https://data-api.ecb.europa.eu/service/data/EXR/A.USD.EUR.SP00.A. Enters: Frontier, converting the euro revenue above.

**Operational data-centre capacity, for AI compute estimated in 16 economies.** Where Epoch AI does not report chip arrivals (Austria, Belgium, Denmark, Finland, France, Germany, Greece, Ireland, Italy, the Netherlands, Poland, Portugal, Spain, Sweden, Taiwan, and Vietnam), AI compute arrived is estimated from operational data-centre capacity read from published figures: Knight Frank, Data Centre Atlas 2026 (https://www.knightfrank.co.uk/site-assets/research/report-pdfs/data-centres/data-centre-atlas-2026.pdf); MUFG, AI Weekly, Europe data-centre market, July 2026 (https://www.mufgamericas.com/sites/default/files/document/mufgamericas_com/2026-07/AI_Weekly_7_31_Europe_Data_Center_Market.pdf); Cushman & Wakefield (https://www.cushmanwakefield.com/en/netherlands/news/2026/09/europese-datacenter-capaciteit-passeert-de-12gw); Bitkom (https://www.bitkom.org/Presse/Presseinformation/KI-Boom-treibt-Rechenzentren-in-Deutschland); Eurobuild CEE (https://eurobuildcee.com/en/news/37369-emea-data-centre-capacity-exceeds-121-gw-as-energy-constraints-slow-growth); AziendaBanca (https://www.aziendabanca.it/notizie/tecno/osservatorio-data-center-7-miliardi-investimenti); Renewable Energy Magazine (https://www.renewableenergymagazine.com/panorama/la-capacidad-operativa-de-los-data-centers-20261008); Taipei Times (https://www.taipeitimes.com/News/feat/archives/2026/08/29/2003863315); and BMI, via TechNode Global (https://technode.global/2026/07/20/vietnam-emerges-as-seas-next-data-center-contender-amid-regional-capacity-shift-bmi/). Licence: none stated; published figures, quoted with their sources. Enters: Frontier for those 16 economies, each flagged in `estimated_inputs.csv`.

### Not in these files

The report also charts context series that never enter the score and are not in this repository: OECD patent statistics, official firm-adoption surveys, private AI investment, national-model downloads, operational data-centre capacity for the other economies, and disclosed government deployments. Their sources are listed in the report's Sources section.

## 3. What this asks of a user

**Cite the index.** Automaton's licence asks for the citation in part 1 with any copy, unchanged, for any purpose.

**Keep the attribution with the data.** Anyone who passes this release on keeps [NOTICE](NOTICE) and this file with it. They carry the copyright and permission notices that the Microsoft (MIT) and Unicode (Unicode License V3) licences require, the credits that the CC BY sources (Anthropic, OpenAI, Epoch AI, OpenRouter, and the World Bank) require, and the indication of changes those licences ask for, which is the "Source values are transformed" statement above.

**Share-alike sources.** Two inputs are published under share-alike licences: Oxford Insights (CC BY-SA 4.0) and UNESCO UIS (CC BY-SA 4.0). Neither's values, nor any indicator score computed from them, is in this repository; they reach these files only inside the Foundations pillar score and the index score.

**Third-party values.** The one third-party value republished unchanged, the World Bank's GDP per capita, remains under the World Bank's CC BY 4.0 licence, and a user may use it on those terms.

**No endorsement.** The organisations listed here supplied data, not conclusions. They do not endorse the index, its rankings, or any interpretation of them; the analysis is Automaton's own.

Questions about a source, or a correction to this file: [research@autmtn.com](mailto:research@autmtn.com).
