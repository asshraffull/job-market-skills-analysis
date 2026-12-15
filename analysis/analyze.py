#!/usr/bin/env python3
"""Analysis for Job Market Skills Analysis. Standard library only.

Reads ../data/job_postings.csv, prints headline insights and writes insights.md
next to this script. The dashboard (../index.html) shows the same numbers.
"""
import csv
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data" / "job_postings.csv"

def load():
    with open(DATA, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))

def money(v):
    return f"€{v:,.2f}"


def main():
    rows = load()
    for r in rows:
        r["salary_eur_year"] = int(r["salary_eur_year"])
    skills = Counter()
    for r in rows:
        for s in r["skills"].split("; "):
            skills[s] += 1
    lines = [f"Postings analysed: {len(rows)} (synthetic sample)", "", "Most in-demand skills:"]
    lines += [f"  {s}: {c} postings ({c/len(rows)*100:.0f}%)" for s, c in skills.most_common(10)]
    lines += ["", "Average salary by role:"]
    role_stats = []
    for role in sorted({r["role"] for r in rows}):
        rr = [r for r in rows if r["role"] == role]
        role_stats.append((role, len(rr), sum(r["salary_eur_year"] for r in rr) / len(rr)))
    for role, n, avg in sorted(role_stats, key=lambda t: t[2], reverse=True):
        lines.append(f"  {role}: {n} postings, avg {money(avg)}/year")
    lines += ["", "Average salary by level:"]
    for lv in ["Entry", "Mid", "Senior"]:
        rr = [r for r in rows if r["level"] == lv]
        lines.append(f"  {lv}: {len(rr)} postings, avg {money(sum(r['salary_eur_year'] for r in rr)/len(rr))}/year")
    out = "\n".join(lines); print(out)
    (HERE / "insights.md").write_text("# Job market insights\n\n```\n" + out + "\n```\n", encoding="utf-8")


if __name__ == "__main__":
    main()
