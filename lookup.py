"""Look up exact framework identifiers. No external packages."""
import csv
import sys
from pathlib import Path

KEYS = ("id", "cis", "csf", "iso", "sp800_53")


def load():
    with Path(__file__).with_name("mapping.csv").open(encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    if not rows or len({r["id"] for r in rows}) != len(rows):
        raise ValueError("Missing records or duplicate objectives")
    if any(None in row or not all(row.values()) for row in rows):
        raise ValueError("Incomplete mapping")
    return rows


def find(rows, query):
    key = query.strip().upper()
    return [r for r in rows if not key or key in [r[k] for k in KEYS] + [r["iso"][2:]]]


if __name__ == "__main__":
    results = find(load(), " ".join(sys.argv[1:]))
    if not results:
        raise SystemExit("No exact identifier found")
    for row in results:
        print(" | ".join(row.values()))
