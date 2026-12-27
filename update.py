"""Write the trial delay counts into this repository.

Reads the open feeds of NewScience, then writes data/by-company.csv, data/by-disease.csv and the tables in README.md.
Python 3.9 or newer, no packages.

    python update.py
"""
import csv
import datetime as dt
import io
import json
import os
import pathlib
import sys
import urllib.request

FEED = os.environ.get("FEED", "https://newscience.ac/api/v1/trial-delays")
HERE = pathlib.Path(__file__).resolve().parent
DATA = HERE / "data"
START, END = "<!-- counts:start -->", "<!-- counts:end -->"
RANKED_FROM = 15


def read(by=None):
    ask = urllib.request.Request(FEED + (f"?by={by}" if by else ""), headers={"User-Agent": "clinical-trial-delays-repo/1.0"})
    with urllib.request.urlopen(ask, timeout=60) as answer:
        return json.load(answer)


def cell(value):
    return str("" if value is None else value).replace("|", "\\|").strip()


def symbol(row):
    return f" ({row['ticker']})" if row["ticker"] and row["ticker"] != row["company"] else ""


def share(row):
    return 100 * row["on_time"] / row["planned"]


def save(name, rows):
    out = io.StringIO()
    sheet = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
    sheet.writeheader()
    sheet.writerows(rows)
    (DATA / name).write_text(out.getvalue(), encoding="utf-8")


def main():
    companies, diseases, answer = read("company"), read("disease"), read()["answer"]
    rows = companies["rows"]
    if len(rows) < 300 or len(diseases["rows"]) < 8:
        sys.exit("The feed looks incomplete, so nothing was written.")
    DATA.mkdir(exist_ok=True)
    save("by-company.csv", rows)
    save("by-disease.csv", diseases["rows"])

    day = dt.date.fromisoformat(companies["read_on"])
    ranked = [r for r in rows if r["planned"] >= RANKED_FROM and r["record_not_updated"] <= r["planned"] / 5]
    ranked.sort(key=lambda r: (-share(r), -r["planned"]))
    parts = [f"**{answer}**\n\nRegistry last read on {day:%B} {day.day}, {day.year}. The file by company holds the {len(rows)} companies that run three or more such trials now or had planned at least five: {sum(r['planned'] for r in rows):,} of these plans. Smaller companies count in the total and in the kinds of disease."]
    parts.append("### By kind of disease\n\n| Kind of disease | Planned trials | On time | Late | Stopped early |\n|---|---|---|---|---|\n" + "\n".join(
        f"| {cell(r['disease'])} | {r['planned']:,} | {r['share_on_time_percent']}% | {round(100 * r['late_or_past_its_date'] / r['planned'])}% | {round(100 * r['stopped_early'] / r['planned'])}% |"
        for r in diseases["rows"]))
    parts.append(f"### By company\n\nCompanies with {RANKED_FROM} or more planned trials that kept at least four in five of those records up to date. "
                 "The last column is what the same kinds of trials (same phase, same kind of disease) did at all companies.\n\n"
                 "| Company | Planned trials | On time | Late | Stopped early | Same kinds, all companies |\n|---|---|---|---|---|---|\n" + "\n".join(
        f"| [{cell(r['company'])}]({r['url']}){symbol(r)} | {r['planned']} | {r['share_on_time_percent']}% | {round(100 * r['late_or_past_its_date'] / r['planned'])}% | {round(100 * r['stopped_early'] / r['planned'])}% | {r['same_kinds_of_trials_on_time_percent']}% |"
        for r in ranked))
    readme = HERE / "README.md"
    head, rest = readme.read_text(encoding="utf-8").split(START, 1)
    readme.write_text(f"{head}{START}\n" + "\n\n".join(parts) + f"\n{END}{rest.split(END, 1)[1]}", encoding="utf-8")
    print(f"{len(rows)} companies, {len(ranked)} ranked, {len(diseases['rows'])} kinds of disease, read on {companies['read_on']}")


if __name__ == "__main__":
    main()
