# Changelog

Each issue of the Global AI Depth Index is released as `v<issue>`, for example `v2027-q1`. A correction to a published issue is released as `v<issue>.<n>`, numbered from 1, and recorded here with what changed, from what, to what, and why.

## v2027-q1 (January 2027)

The first issue takes the name of the quarter it opens. It was released on 8 December 2026 as Q4 2026 and is Q1 2027 from 1 January 2027, its official date, as every later issue is named for the coming quarter and dated its first day. No score, rank, or range changes, and the method is unchanged.

- Data in `data/2027-q1/`: the five CSV files are identical to those in `data/2026-q4/`. `index.json` and `datapackage.json` carry the new name, date, citation, and addresses.
- The method as published, in `methodology/2027-q1.md`, says when the issue was first released, and under what name.
- `data/2026-q4/`, `methodology/2026-q4.md`, and the releases under the first name stay in the [GitHub repository](https://github.com/autmtn-ai/global-ai-depth-index), so links and citations to them go on working. The report's old address leads to the new one.

## v2026-q4.5 (December 2026)

A correction to the Q4 2026 issue: labels, notes, and one new field. No score, rank, or range changes, and the method is unchanged.

- `index.json`, `scores.csv`, and `estimated_inputs.csv`: 35 economies whose reach is the average Microsoft gives their region are marked as having an estimated input, and `measured_directly_pct` leaves that input out. They were counted as measured. 82 ranked economies now carry an estimated input, from 52; five of the 35 carried one already.
- `index.json`: `has_estimated_input` is given for the 24 economies not ranked, which all rest on estimates. `rank_with_five_more_points` is new: the place an economy would hold with five more points and every other score unchanged.
- `methodology/2026-q4.md`: the regional averages are explained; 41 countries sit at the ceiling of developer growth, from 39; and the statement that missing data cannot help a country is removed.
- `datapackage.json`: the descriptions of the estimate flags, `status`, and `position` say which estimates are the index's own.

## v2026-q4.4 (December 2026)

A correction to descriptions only. No data changes.

- `datapackage.json`, `README.md`, and `methodology/2026-q4.md`: the peer line is described as the score expected for an economy's income per person and population, from "the score countries of similar income per person and population reach". The peers in `peers.csv` are described as the five closest matches on the two measures combined, because the closest economies are not always similar: no economy is close to the United States in both.

## v2026-q4.3 (December 2026)

A correction to the column notes only. No data changes.

- `datapackage.json`: the description of the `position` column in `peer_comparison.csv` uses the label the data carries, `not called (usage estimated)`, and says when a position is called: only when the whole range is on one side of the peer line and none of the economy's usage figures is estimated.

## v2026-q4.2 (December 2026)

A correction to the Q4 2026 issue, bringing the files in line with the published page. No score, rank, or range changes, and the method is unchanged.

- `index.json` and `peer_comparison.csv`: the 32 economies not called against their peers because usage inputs are estimated are labelled `not called (usage estimated)`, from `not called (partly estimated)`, as the report says. Only the label changes.
- `index.json` and `datapackage.json`: the citation and homepage links end in a slash, as the report's own address does.
- `datapackage.json`: the recorded size and hash of `scores.csv` and `peer_comparison.csv` match the files.
- `scripts/add_issue.py`: file addresses are built from the page address without its closing slash.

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
