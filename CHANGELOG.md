# Changelog

Each issue of the Global AI Depth Index is released as `v<issue>`, for example `v2026-q4`. A correction to a published issue is released as `v<issue>.<n>`, numbered from 1, and recorded here with what changed, from what, to what, and why.

## v2026-q4.1 (December 2026)

A correction to the Q4 2026 issue. No score, rank, or range changes, and the method is unchanged.

- `scores.csv` and `datapackage.json`: the `report_section` column is removed. It marked the economies the issue covers in its regional sections, which is the report's editorial structure, not a property of the data. `scores.csv` now has 27 columns.
- `README.md` and `CITATION.cff`: the universe is described as 195 economies (the 193 UN member states, Taiwan, and Hong Kong), not all of the world's economies; the citation links end in a slash; the repository is now `autmtn-ai/global-ai-depth-index`.

## v2026-q4 (December 2026)

The first issue. Methodology version 1.0.

- 195 economies scored and 171 ranked, each rank with its range across 5,000 simulations.
- Data in `data/2026-q4/`: `scores.csv`, `pillars.csv`, `estimated_inputs.csv`, `peer_comparison.csv`, `peers.csv`, the data package `datapackage.json`, and the issue's published `index.json`.
- The method as published, in `methodology/2026-q4.md`.
- Licence: CC BY-ND 4.0, with the permission for news organisations. Sources, licences, and attribution in `ATTRIBUTION.md` and `NOTICE`.
