#!/usr/bin/env python3
"""Filter the HSK tone-practice CSV by its source-tool level tag."""
import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "items.csv"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--level", type=int, choices=range(1, 7), metavar="1..6")
    group.add_argument("--all", action="store_true", help="include all rows")
    parser.add_argument("--format", choices=("csv", "json"), default="csv")
    args = parser.parse_args()

    with DATA.open(encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    selected = rows if args.all else [row for row in rows if int(row["level"]) == args.level]

    if args.format == "json":
        json.dump(selected, sys.stdout, ensure_ascii=False, indent=2)
        sys.stdout.write("\n")
    else:
        writer = csv.DictWriter(sys.stdout, fieldnames=rows[0].keys(), lineterminator="\n")
        writer.writeheader()
        writer.writerows(selected)


if __name__ == "__main__":
    main()
