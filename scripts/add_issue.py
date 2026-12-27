#!/usr/bin/env python3
"""Add one issue of the Global AI Depth Index to this repository.

On publication day, run it against the issue's published index.json:

    python3 scripts/add_issue.py <issue> <path to index.json>

    e.g. python3 scripts/add_issue.py 2027-q1 ../deck/public/quarterly/2027-q1/assets/index.json

It writes data/<issue>/: index.json (a byte-for-byte copy of the published file), the tidy CSV tables, and
datapackage.json. Every value comes from index.json and nothing else; the rights, citation, attribution, and changes
text are copied from its metadata.rights block word for word. Standard library only. It refuses to write if the file is
not the shape it expects, so a change to the published file cannot slip into the repository unnoticed.
"""

import csv
import hashlib
import io
import json
import shutil
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
PILLARS = ["Reach", "Intensity", "Builders", "Foundations", "Frontier"]

# ISO 3166-1 alpha-3 to alpha-2, for the 195 economies the index scores.
ISO2 = {
    "AFG": "AF", "AGO": "AO", "ALB": "AL", "AND": "AD", "ARE": "AE", "ARG": "AR", "ARM": "AM", "ATG": "AG", "AUS": "AU",
    "AUT": "AT", "AZE": "AZ", "BDI": "BI", "BEL": "BE", "BEN": "BJ", "BFA": "BF", "BGD": "BD", "BGR": "BG", "BHR": "BH",
    "BHS": "BS", "BIH": "BA", "BLR": "BY", "BLZ": "BZ", "BOL": "BO", "BRA": "BR", "BRB": "BB", "BRN": "BN", "BTN": "BT",
    "BWA": "BW", "CAF": "CF", "CAN": "CA", "CHE": "CH", "CHL": "CL", "CHN": "CN", "CIV": "CI", "CMR": "CM", "COD": "CD",
    "COG": "CG", "COL": "CO", "COM": "KM", "CPV": "CV", "CRI": "CR", "CUB": "CU", "CYP": "CY", "CZE": "CZ", "DEU": "DE",
    "DJI": "DJ", "DMA": "DM", "DNK": "DK", "DOM": "DO", "DZA": "DZ", "ECU": "EC", "EGY": "EG", "ERI": "ER", "ESP": "ES",
    "EST": "EE", "ETH": "ET", "FIN": "FI", "FJI": "FJ", "FRA": "FR", "FSM": "FM", "GAB": "GA", "GBR": "GB", "GEO": "GE",
    "GHA": "GH", "GIN": "GN", "GMB": "GM", "GNB": "GW", "GNQ": "GQ", "GRC": "GR", "GRD": "GD", "GTM": "GT", "GUY": "GY",
    "HKG": "HK", "HND": "HN", "HRV": "HR", "HTI": "HT", "HUN": "HU", "IDN": "ID", "IND": "IN", "IRL": "IE", "IRN": "IR",
    "IRQ": "IQ", "ISL": "IS", "ISR": "IL", "ITA": "IT", "JAM": "JM", "JOR": "JO", "JPN": "JP", "KAZ": "KZ", "KEN": "KE",
    "KGZ": "KG", "KHM": "KH", "KIR": "KI", "KNA": "KN", "KOR": "KR", "KWT": "KW", "LAO": "LA", "LBN": "LB", "LBR": "LR",
    "LBY": "LY", "LCA": "LC", "LIE": "LI", "LKA": "LK", "LSO": "LS", "LTU": "LT", "LUX": "LU", "LVA": "LV", "MAR": "MA",
    "MCO": "MC", "MDA": "MD", "MDG": "MG", "MDV": "MV", "MEX": "MX", "MHL": "MH", "MKD": "MK", "MLI": "ML", "MLT": "MT",
    "MMR": "MM", "MNE": "ME", "MNG": "MN", "MOZ": "MZ", "MRT": "MR", "MUS": "MU", "MWI": "MW", "MYS": "MY", "NAM": "NA",
    "NER": "NE", "NGA": "NG", "NIC": "NI", "NLD": "NL", "NOR": "NO", "NPL": "NP", "NRU": "NR", "NZL": "NZ", "OMN": "OM",
    "PAK": "PK", "PAN": "PA", "PER": "PE", "PHL": "PH", "PLW": "PW", "PNG": "PG", "POL": "PL", "PRK": "KP", "PRT": "PT",
    "PRY": "PY", "QAT": "QA", "ROU": "RO", "RUS": "RU", "RWA": "RW", "SAU": "SA", "SDN": "SD", "SEN": "SN", "SGP": "SG",
    "SLB": "SB", "SLE": "SL", "SLV": "SV", "SMR": "SM", "SOM": "SO", "SRB": "RS", "SSD": "SS", "STP": "ST", "SUR": "SR",
    "SVK": "SK", "SVN": "SI", "SWE": "SE", "SWZ": "SZ", "SYC": "SC", "SYR": "SY", "TCD": "TD", "TGO": "TG", "THA": "TH",
    "TJK": "TJ", "TKM": "TM", "TLS": "TL", "TON": "TO", "TTO": "TT", "TUN": "TN", "TUR": "TR", "TUV": "TV", "TWN": "TW",
    "TZA": "TZ", "UGA": "UG", "UKR": "UA", "URY": "UY", "USA": "US", "UZB": "UZ", "VCT": "VC", "VEN": "VE", "VNM": "VN",
    "VUT": "VU", "WSM": "WS", "YEM": "YE", "ZAF": "ZA", "ZMB": "ZM", "ZWE": "ZW",
}


def fail(msg):
    sys.exit(f"add_issue: {msg}")


def num(v):
    """A number as the published file writes it; whole-number ranks without the trailing .0; empty for null."""
    if v is None:
        return ""
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, float) and v.is_integer():
        return str(int(v))
    return str(v)


def pair(v, i):
    return num(v[i]) if isinstance(v, list) and len(v) == 2 else ""


def write_csv(path, header, rows):
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(header)
    w.writerows(rows)
    path.write_text(buf.getvalue(), encoding="utf-8")


# Field descriptions for the datapackage. Units and meanings follow the report's "How the index is built".
ID = [
    {"name": "iso3", "type": "string", "description": "ISO 3166-1 alpha-3 code.", "constraints": {"required": True, "pattern": "[A-Z]{3}"}},
    {"name": "iso2", "type": "string", "description": "ISO 3166-1 alpha-2 code. Namibia is NA: read this column with no missing-value markers other than the empty string.", "constraints": {"required": True, "pattern": "[A-Z]{2}"}},
    {"name": "name", "type": "string", "description": "The economy's name in English, as the report writes it."},
]
SCORE_FIELDS = ID + [
    {"name": "region", "type": "string", "description": "The region the report shows the economy in: the World Bank's regions, with East Asia and Pacific shown as East Asia and as Southeast Asia and the Pacific, and Europe and Central Asia as Europe and as Central Asia and the Caucasus (Afghanistan and Pakistan with South Asia)."},
    {"name": "world_bank_region", "type": "string", "description": "The World Bank's own region."},
    {"name": "income_group", "type": "string", "description": "The World Bank's income group."},
    {"name": "status", "type": "string", "description": "ranked, or not ranked (scored, with a provisional score, because less than 75% of its index weight rests on data or no usage figure is published for it).", "constraints": {"enum": ["ranked", "not ranked"]}},
    {"name": "rank", "type": "integer", "description": "Rank among the ranked economies, 1 is first. Empty when not ranked."},
    {"name": "rank_low", "type": "integer", "description": "Best place in the rank range: the 5th percentile of the economy's simulated rank across 5,000 simulations of the weights, the measurement error of the data, and the estimates. A sensitivity range, not a confidence interval."},
    {"name": "rank_high", "type": "integer", "description": "Worst place in the rank range (95th percentile of the simulated rank)."},
    {"name": "median_rank", "type": "number", "description": "Median simulated rank."},
    {"name": "share_of_simulations_ranked_first", "type": "number", "description": "Share of the 5,000 simulations in which the economy ranks first, 0 to 1."},
    {"name": "score", "type": "number", "unit": "points, 0 to 100", "description": "The Global AI Depth Index score. Provisional where status is not ranked."},
    {"name": "score_low", "type": "number", "unit": "points, 0 to 100", "description": "5th percentile of the simulated score."},
    {"name": "score_high", "type": "number", "unit": "points, 0 to 100", "description": "95th percentile of the simulated score."},
    {"name": "provisional", "type": "boolean", "description": "True where the score is provisional (the economy is scored, not ranked)."},
    {"name": "per_person_score", "type": "number", "unit": "points, 0 to 100", "description": "The four per-person pillars alone (Frontier weight set to zero)."},
    {"name": "per_person_rank", "type": "integer", "description": "Rank on the per-person score, among the same ranked economies."},
    {"name": "frontier_score", "type": "number", "unit": "points, 0 to 100", "description": "The Frontier pillar, in absolute terms."},
    {"name": "frontier_rank", "type": "integer", "description": "Rank on the Frontier pillar alone; empty where the economy has no frontier capability or is not ranked."},
    {"name": "frontier_models", "type": "number", "unit": "points, 0 to 100", "description": "Frontier's models half: notable and large-scale models, top-ranked model families, the use of a country's models, and AI unicorns."},
    {"name": "frontier_stack", "type": "number", "unit": "points, 0 to 100", "description": "Frontier's hardware half: accelerator design, the hardware supply chain, and AI compute arrived."},
    {"name": "coverage_pct", "type": "number", "unit": "percent of nominal index weight", "description": "Share of index weight resting on data (measured values, census zeros, and values derived from a related measured source). A country is ranked only at 75 or more."},
    {"name": "measured_directly_pct", "type": "number", "unit": "percent of nominal index weight", "description": "Share of index weight measured directly: leaves out values estimated by a fixed rule and values derived from a related measured source."},
    {"name": "partly_estimated", "type": "boolean", "description": "True where the index itself estimates or bridges a usage indicator (reach or usage intensity). Its estimate's error widens the rank range; the report draws these ranges dashed."},
    {"name": "has_estimated_input", "type": "boolean", "description": "True where any input is estimated or derived (a usage indicator, another input such as AI compute estimated from data-centre capacity, or a regional average that Microsoft gives in place of the economy's own reach). These are the economies the report marks partly estimated, with a dagger."},
    {"name": "not_ranked_reason", "type": "string", "description": "For an economy scored but not ranked: why, and which sources do not cover it."},
]
PILLAR_FIELDS = ID + [
    {"name": "status", "type": "string", "description": "ranked, or not ranked.", "constraints": {"enum": ["ranked", "not ranked"]}},
    {"name": "pillar", "type": "string", "description": "Reach, Intensity, Builders, Foundations, or Frontier.", "constraints": {"enum": PILLARS}},
    {"name": "pillar_weight", "type": "number", "unit": "share of the index, 0 to 1", "description": "The pillar's published weight."},
    {"name": "score", "type": "number", "unit": "points, 0 to 100", "description": "The pillar score."},
    {"name": "rank", "type": "integer", "description": "Rank on the pillar among ranked economies; empty for economies not ranked."},
]
ESTIMATE_FIELDS = ID + [
    {"name": "input", "type": "string", "description": "The input that is estimated or derived, by name (no value is published)."},
    {"name": "basis", "type": "string", "description": "How it was estimated or derived."},
    {"name": "usage_indicator", "type": "boolean", "description": "True where the index itself estimated or bridged a usage indicator (the partly_estimated flag); false for the regional averages Microsoft gives."},
]
PEER_FIELDS = ID + [
    {"name": "gdp_per_capita_usd", "type": "number", "unit": "current US dollars", "description": "GDP per capita, latest year (World Bank, NY.GDP.PCAP.CD). Third-party data: World Bank, CC BY 4.0."},
    {"name": "gap_to_peer_line", "type": "number", "unit": "points, 0 to 100 scale", "description": "Score minus the peer line: the score expected for the economy's income per person and population, fitted across the ranked economies with a GDP figure. For comparison only; it enters no score."},
    {"name": "gap_low", "type": "number", "unit": "points", "description": "5th percentile of the simulated gap."},
    {"name": "gap_high", "type": "number", "unit": "points", "description": "95th percentile of the simulated gap."},
    {"name": "position", "type": "string", "description": "above (ahead of its peers), below (behind its peers), within (in line with its peers), or not called (usage estimated): a position is called only when the whole range is on one side of the line and the index has estimated none of the economy's usage figures."},
]
PEER_LIST_FIELDS = ID + [
    {"name": "peer_order", "type": "integer", "description": "Order in which the report lists the peer."},
    {"name": "peer_iso3", "type": "string", "description": "The peer's ISO 3166-1 alpha-3 code."},
    {"name": "peer_name", "type": "string", "description": "The peer's name."},
    {"name": "peer_rank", "type": "integer", "description": "The peer's rank."},
    {"name": "peer_score", "type": "number", "unit": "points, 0 to 100", "description": "The peer's score."},
    {"name": "peer_gap_to_peer_line", "type": "number", "unit": "points", "description": "The peer's own gap to the peer line."},
]


def main():
    if len(sys.argv) != 3:
        fail("usage: python3 scripts/add_issue.py <issue, e.g. 2027-q1> <path to the issue's published index.json>")
    issue, src = sys.argv[1], Path(sys.argv[2])
    raw = src.read_bytes()
    d = json.loads(raw)
    m, countries = d["metadata"], d["countries"]
    rights = m["rights"]
    for k in ("rights", "citation", "changes", "attribution", "analysis_only"):
        if k not in rights:
            fail(f"metadata.rights.{k} is missing")
    if [p["name"] for p in m["pillars"]] != PILLARS:
        fail("the pillars are not the five this script knows")
    missing = sorted({c["iso3"] for c in countries} - ISO2.keys())
    if missing:
        fail(f"no alpha-2 code for {missing}; add them to ISO2")
    if len(countries) != m["countries_scored"]:
        fail("countries list and countries_scored disagree")
    weight = {p["name"]: p["weight"] for p in m["pillars"]}

    out = REPO / "data" / issue
    out.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(src, out / "index.json")

    order = sorted(countries, key=lambda c: (c["rank"] is None, c["rank"] or 0, -(c["score"] or 0), c["name"]))
    ident = lambda c: [c["iso3"], ISO2[c["iso3"]], c["name"]]

    scores = []
    for c in order:
        fh = c.get("frontier_halves") or {}
        dc = c.get("data_coverage") or {}
        direct = dc.get("directly_measured_weight_share")
        scores.append(ident(c) + [
            c["group"], c["wb_region"], c["income_group"], c["status"],
            num(c["rank"]), pair(c.get("rank_range_90"), 0), pair(c.get("rank_range_90"), 1),
            num(c.get("median_rank_mc")), num(c.get("share_of_draws_ranked_first")),
            num(c["score"]), pair(c.get("score_range_90"), 0), pair(c.get("score_range_90"), 1),
            num(bool(c.get("provisional", False))),
            num(c.get("per_person_score")), num(c.get("per_person_rank")),
            num(c.get("frontier_score", c["pillar_scores"]["Frontier"])), num(c.get("frontier_rank")),
            num(fh.get("models")), num(fh.get("stack")),
            num(c["coverage_pct"]), "" if direct is None else num(round(direct * 100, 1)),
            num(bool(c.get("partly_estimated", False))), num(bool(c.get("has_estimated_input", False))),
            c.get("reason", "") or "",
        ])
    write_csv(out / "scores.csv", [f["name"] for f in SCORE_FIELDS], scores)

    pillars = []
    for c in order:
        for p in PILLARS:
            pillars.append(ident(c) + [c["status"], p, num(weight[p]), num(c["pillar_scores"][p]), num((c.get("pillar_ranks") or {}).get(p))])
    write_csv(out / "pillars.csv", [f["name"] for f in PILLAR_FIELDS], pillars)

    estimates = []
    for c in order:
        usage = {e["indicator"] for e in (c.get("estimated_usage_cells") or [])}
        for e in c.get("estimated_inputs") or []:
            estimates.append(ident(c) + [e["name"], e["basis"], num(e["indicator"] in usage)])
    write_csv(out / "estimated_inputs.csv", [f["name"] for f in ESTIMATE_FIELDS], estimates)

    peers, peer_lists = [], []
    for c in order:
        inc = c.get("income")
        if not inc:
            continue
        peers.append(ident(c) + [num(inc.get("gdp_per_capita_usd")), num(inc.get("residual")),
                                 pair(inc.get("residual_range_90"), 0), pair(inc.get("residual_range_90"), 1), inc.get("position") or ""])
        for i, p in enumerate(inc.get("peers") or [], 1):
            peer_lists.append(ident(c) + [str(i), p["iso3"], p["name"], num(p.get("rank")), num(p.get("score")), num(p.get("residual"))])
    write_csv(out / "peer_comparison.csv", [f["name"] for f in PEER_FIELDS], peers)
    write_csv(out / "peers.csv", [f["name"] for f in PEER_LIST_FIELDS], peer_lists)

    # The datapackage: rights, citation, changes, and attribution copied word for word from metadata.rights.
    def res(name, path, title, description, fields, pk):
        body = (out / path).read_bytes()
        return {
            "name": name, "path": path, "title": title, "description": description,
            "profile": "tabular-data-resource", "format": "csv", "mediatype": "text/csv", "encoding": "utf-8",
            "bytes": len(body), "hash": hashlib.md5(body).hexdigest(),
            "dialect": {"delimiter": ",", "header": True, "lineTerminator": "\n", "quoteChar": "\""},
            "schema": {"fields": fields, "primaryKey": pk, "missingValues": [""]},
        }

    url = rights["citation"].rsplit(" ", 1)[-1]
    page = url.rstrip("/")  # the citation may end in a slash; file addresses are built from the bare page
    pkg = {
        "profile": "data-package",
        "name": f"global-ai-depth-index-{issue}",
        "title": f"{m['full_name']}, {m['edition']}",
        "description": (f"{m['full_name']} scores {m['countries_scored']} economies ({m['universe']}) on how deeply AI is used and "
                        f"built, and ranks {m['countries_ranked']}. Published in {m['publication']}, {m['edition_date']}. "
                        "Scores, ranks, rank ranges, pillar scores, coverage, and estimate flags, from the issue's published index.json."),
        "version": f"{issue} (methodology {m['method_version']})",
        "homepage": url,
        "keywords": ["artificial intelligence", "AI adoption", "AI diffusion", "composite index", "country ranking", "quarterly report"],
        "contributors": [{"title": "Automaton", "role": "author", "path": "https://autmtn.com", "email": "research@autmtn.com"}],
        "licenses": [{"name": "CC-BY-ND-4.0", "title": "Creative Commons Attribution-NoDerivatives 4.0 International",
                      "path": "https://creativecommons.org/licenses/by-nd/4.0/"}],
        "rights": rights["rights"],
        "citation": rights["citation"],
        "changes": rights["changes"],
        "analysis_only": rights["analysis_only"],
        "sources": [{"title": a} for a in rights["attribution"]],
        "resources": [
            res("scores", "scores.csv", "Scores, ranks, and ranges", "One row per economy: the index score and rank, the rank and score ranges, the per-person and Frontier views, coverage, and estimate flags.", SCORE_FIELDS, ["iso3"]),
            res("pillars", "pillars.csv", "Pillar scores", "One row per economy and pillar: the five pillar scores and ranks, with each pillar's weight.", PILLAR_FIELDS, ["iso3", "pillar"]),
            res("estimated-inputs", "estimated_inputs.csv", "Estimated and derived inputs", "One row per estimated or derived input, for ranked economies: which input, and how it was estimated. No input values are published.", ESTIMATE_FIELDS, ["iso3", "input"]),
            res("peer-comparison", "peer_comparison.csv", "Comparison with peers", "Each ranked economy's distance from the peer line, with the range, and the World Bank GDP per capita the line uses.", PEER_FIELDS, ["iso3"]),
            res("peers", "peers.csv", "Peers named for each economy", "The five economies closest to each one on income per person and population combined, with their rank, score, and gap. They are the closest matches, which does not mean they are close on both.", PEER_LIST_FIELDS, ["iso3", "peer_iso3"]),
            {"name": "index-json", "path": "index.json", "title": "The published index.json", "format": "json", "mediatype": "application/json",
             "description": f"The issue's published data file, byte for byte as served at {page}/assets/index.json, with the method's metadata.",
             "bytes": len(raw), "hash": hashlib.md5(raw).hexdigest()},
        ],
    }
    (out / "datapackage.json").write_text(json.dumps(pkg, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    ranked = sum(c["status"] == "ranked" for c in countries)
    print(f"data/{issue}: {len(scores)} economies ({ranked} ranked), {len(pillars)} pillar rows, "
          f"{len(estimates)} estimated inputs, {len(peers)} peer comparisons, {len(peer_lists)} peer rows")


if __name__ == "__main__":
    main()
