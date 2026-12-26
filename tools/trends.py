"""Reproducible, read-only snapshot comparison. Python 3.9+, standard library."""
import argparse
import csv
from datetime import date
import io
import json
from pathlib import Path
import re
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]
UPSTREAM = "https://raw.githubusercontent.com/LinklyAI/best-skills/main/data/"
FILES = {
    "raw/skills-sh.csv": ("view", "source", "name", "installs", "rank"),
    "rankings/best-100.csv": ("skill_key", "rank"),
    "rankings/social-buzz.csv": ("skill_key", "gh_mentions_7d", "buzz_shared"),
}
METRICS = ("installs", "rank", "best", "mentions", "citations")


def read_csv(day, filename, data):
    if data:
        raw = (data / day / filename).read_bytes()
    else:
        with urlopen(UPSTREAM + day + "/" + filename, timeout=40) as response:
            raw = response.read()
    rows = csv.DictReader(io.StringIO(raw.decode("utf-8-sig")))
    if not set(FILES[filename]).issubset(rows.fieldnames or []):
        raise ValueError(f"{day}/{filename} has changed schema")
    records = list(rows)
    if not records or any(None in r or None in r.values() for r in records):
        raise ValueError(f"Empty or malformed source {day}/{filename}")
    return records


def number(value, minimum=0):
    if value in ("", None):
        return None
    if isinstance(value, bool) or not re.fullmatch(r"[0-9]+", str(value)) or int(value) < minimum:
        raise ValueError(f"Invalid count or rank {value!r}")
    return int(value)


def snapshot(day, data):
    index = {}
    seen = set()
    for filename in FILES:
        for r in read_csv(day, filename, data):
            if filename.startswith("raw"):
                if r["view"] != "all-time":
                    continue
                key = (r["source"] + "/" + r["name"]).lower()
                values = dict(installs=number(r["installs"]), rank=number(r["rank"], 1))
            else:
                if not r["skill_key"].startswith("ss:"):
                    continue
                key = r["skill_key"][3:].lower()
                if "best-100" in filename:
                    values = dict(best=number(r["rank"], 1))
                else:
                    values = dict(mentions=number(r["gh_mentions_7d"]) if r["buzz_shared"].lower() == "false" else None)
            if (filename, key) in seen:
                raise ValueError(f"Duplicate observation for {key}")
            seen.add((filename, key))
            index.setdefault(key, {}).update(values)
    if not any("rank" in r for r in index.values()):
        raise ValueError("Missing all-time view")
    return index


def difference(old, new):
    return None if old is None or new is None else new - old


def compare(dates, data=None, citations=None, extra=()):
    days = sorted(set(date.fromisoformat(d).isoformat() for d in dates))
    if len(days) < 2:
        raise ValueError("Supply at least two distinct dates")
    sets = {day: snapshot(day, data) for day in days}
    catalogue = json.loads((ROOT / "collections.json").read_text(encoding="utf-8"))
    targets = [(group, f"SebGuo/{repo}/{name}") for group, row in catalogue.items()
               for name in row["skills"] for repo in (group, "fintech-agent-skills")]
    targets.extend(("Reference", key) for key in extra)
    keys = [k.lower() for _, k in targets]
    if len(set(keys)) != len(keys) or any(not re.fullmatch(r"[a-z0-9_.-]+/[a-z0-9_.-]+/[a-z0-9_.-]+", k) for k in keys):
        raise ValueError("Expected unique owner/repository/skill keys")
    samples = {}
    if citations:
        with citations.open(encoding="utf-8-sig", newline="") as stream:
            for r in csv.DictReader(stream):
                key = r["key"].lower()
                item = (r["date"], key)
                valid = number(r["verified"])
                total = number(r["observed"], 1)
                if (item in samples or key not in keys or item[0] not in sets or
                        None in (valid, total) or valid > total or not r["panel"].strip()):
                    raise ValueError(f"Invalid citation panel {item}")
                samples[item] = (valid, total, r["panel"].strip())
    result = []
    for group, key in targets:
        series = []
        for day in days:
            row = sets[day].get(key.lower(), {})
            point = {m: row.get(m) for m in METRICS}
            if (day, key.lower()) in samples:
                point["citations"], point["answers"], point["panel"] = samples[day, key.lower()]
            series.append(point)
        first, last = series[0], series[-1]
        delta = {m: difference(first[m], last[m]) for m in METRICS}
        if (first.get("panel"), first.get("answers")) != (last.get("panel"), last.get("answers")):
            delta["citations"] = None
        result.append(dict(group=group, key=key, series=series, delta=delta))
    return dict(dates=days, rows=result, source=UPSTREAM)


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("dates", nargs="+")
    cli.add_argument("--data", type=Path, help="Local dated LinklyAI data folder instead of network")
    cli.add_argument("--citations", type=Path, help="Aggregate verified answer counts only")
    cli.add_argument("--reference", action="append", default=[], help="owner/repository/skill")
    cli.add_argument("--out", type=Path, required=True)
    args = cli.parse_args()
    output = compare(args.dates, args.data, args.citations, args.reference)
    tmp = args.out.with_suffix(".tmp.json")
    if tmp == args.out:
        cli.error("Use a destination other than .tmp.json")
    with tmp.open("x", encoding="utf-8") as file:
        json.dump(output, file, ensure_ascii=False, indent=2)
        file.write("\n")
    tmp.replace(args.out)
