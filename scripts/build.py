"""Build recorded migrant deaths and disappearances since 2014 from the IOM Missing Migrants Project file that IOM
maintains on the Humanitarian Data Exchange (HDX). The file address is resolved through the HDX API on every run.

Writes data/incidents.csv (one row per IOM entry), data/yearly-totals.csv and yearly totals by route, region and cause.
Standard library only. Run: python3 scripts/build.py
"""
import collections
import csv
import datetime as dt
import html
import io
import json
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = "https://data.humdata.org/api/3/action/package_show?id=missing-migrants-project-data"
UA = {"User-Agent": "DataHub (+https://datahub.io)"}
# The misspelling "coodinates" is IOM's
HEADER = ["web_id", "region", "reported_date", "number_dead", "number_missing", "total_dead_and_missing",
          "number_of_survivors", "number_of_female", "number_of_male", "number_of_children", "cause_death",
          "country_of_incident", "location_description", "unsd_geographic_grouping", "location_coodinates",
          "migration_route", "information_source", "url", "source_quality", "region_origin", "country_origin"]
OUT = ["incident_id", "entry", "date", "year", "region", "route", "country", "location", "latitude", "longitude",
       "dead", "missing", "dead_and_missing", "survivors", "female", "male", "children", "cause", "region_of_origin",
       "country_of_origin", "source_quality", "source_url", "identical_to_earlier_entry"]
# IOM's information_source column is left out on purpose: its free text sometimes names relatives of the dead and staff.
NO_ROUTE = "No route recorded"


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=180).read()


def text(v):
    return re.sub(r"\s+", " ", html.unescape(v)).strip()


def number(v):
    """Whole number or blank. IOM writes one value with a thousands comma ("1,022", the shipwreck of 18 April 2015)."""
    if not v.strip():
        return None
    assert re.fullmatch(r"-?\d{1,3}(,\d{3})+|-?\d+", v), f"not a whole number: {v!r}"
    return int(v.replace(",", ""))


def write(name, header, rows):
    with open(ROOT / "data" / f"{name}.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=header, lineterminator="\n")
        w.writeheader()
        w.writerows({k: ("" if r[k] is None else r[k]) for k in header} for r in rows)


def totals(rows):
    return {"incidents": len({r["incident_id"] for r in rows}), "dead": sum(r["dead"] or 0 for r in rows),
            "missing": sum(r["missing"] or 0 for r in rows), "dead_and_missing": sum(r["dead_and_missing"] for r in rows)}


def main():
    package = json.loads(get(API))["result"]
    files = [r for r in package["resources"] if r["format"].upper() == "CSV" and "missing-migrants" in r["name"]]
    assert len(files) == 1, [r["name"] for r in package["resources"]]
    raw = get(files[0].get("download_url") or files[0]["url"])
    (ROOT / "archive").mkdir(exist_ok=True)
    (ROOT / "archive" / "iom-missing-migrants-project-data.csv").write_bytes(raw)
    reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig"), newline=""))
    assert reader.fieldnames == HEADER, reader.fieldnames
    source = list(reader)
    assert len(source) > 23000, len(source)

    rows, seen = [], set()
    for s in source:
        key = tuple(s[c] for c in HEADER)
        day = dt.date.fromisoformat(s["reported_date"])
        assert re.fullmatch(r"\d{4}\.MMP\d+", s["web_id"]) and s["web_id"][:4] == str(day.year), s["web_id"]
        lat, lon = [p.strip() for p in s["location_coodinates"].split(",")] if s["location_coodinates"].strip() else ("", "")
        assert not lat or (abs(float(lat)) <= 90 and abs(float(lon)) <= 180), s["location_coodinates"]
        r = {"incident_id": s["web_id"], "date": day.isoformat(), "year": day.year, "region": text(s["region"]),
             "route": text(s["migration_route"]), "country": text(s["country_of_incident"]),
             "location": text(s["location_description"]), "latitude": lat, "longitude": lon,
             "dead": number(s["number_dead"]), "missing": number(s["number_missing"]),
             "dead_and_missing": number(s["total_dead_and_missing"]), "survivors": number(s["number_of_survivors"]),
             "female": number(s["number_of_female"]), "male": number(s["number_of_male"]),
             "children": number(s["number_of_children"]), "cause": text(s["cause_death"]),
             "region_of_origin": text(s["region_origin"]), "country_of_origin": text(s["country_origin"]),
             "source_quality": number(s["source_quality"]), "source_url": text(s["url"]), "identical_to_earlier_entry": "true" if key in seen else "false"}
        seen.add(key)
        assert (r["dead"] or 0) + (r["missing"] or 0) == r["dead_and_missing"], (s["web_id"], "dead + missing is not the total")
        assert r["dead_and_missing"] >= 0 and r["source_quality"] in range(1, 6), s["web_id"]
        rows.append(r)

    # An incident can have several entries (one per nationality, or per body found). Number them in a fixed order.
    rows.sort(key=lambda r: (r["date"], r["incident_id"], [str(r[c]) for c in OUT if c not in ("incident_id", "entry", "date")]))
    count = collections.Counter()
    for r in rows:
        count[r["incident_id"]] += 1
        r["entry"] = count[r["incident_id"]]
    write("incidents", OUT, rows)

    years = sorted({r["year"] for r in rows})
    assert years[0] == 2014 and years == list(range(2014, years[-1] + 1)), years
    # The year is unfinished while IOM's file was last updated within it
    updated = int(files[0]["last_modified"][:4])
    yearly = []
    for y in years:
        rs = [r for r in rows if r["year"] == y]
        yearly.append({"year": y, **totals(rs), "last_date": max(r["date"] for r in rs),
                       "part_year": "true" if y >= updated else "false"})
    grand = sum(r["dead_and_missing"] for r in rows)
    assert grand > 80000 and sum(t["dead_and_missing"] for t in yearly) == grand, grand
    write("yearly-totals", list(yearly[0]), yearly)

    for name, col in [("yearly-by-route", "route"), ("yearly-by-region", "region"), ("yearly-by-cause", "cause")]:
        groups = collections.defaultdict(list)
        for r in rows:
            groups[(r["year"], r[col] or NO_ROUTE)].append(r)
        out = [{"year": y, col: g, **totals(rs)} for (y, g), rs in sorted(groups.items())]
        assert sum(o["dead_and_missing"] for o in out) == grand, name
        write(name, ["year", col, "incidents", "dead", "missing", "dead_and_missing"], out)
    same = [r for r in rows if r["identical_to_earlier_entry"] == "true"]
    print(f"{len(rows)} entries, {len(count)} incidents, {rows[0]['date']} to {rows[-1]['date']}, {grand} dead or missing; "
          f"{len(same)} identical entries ({sum(r['dead_and_missing'] for r in same)} people)")


if __name__ == "__main__":
    main()
