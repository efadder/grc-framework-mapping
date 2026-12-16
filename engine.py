"""Evaluate explicit evidence assertions against a dated policy pack."""
import csv
from pathlib import Path
from datetime import date
from report import decision


def evaluate(data):
    today = date.fromisoformat(data["as_of"])
    with Path(__file__).with_name("mapping.csv").open(encoding="utf8") as f:
        mapping = {r["id"]: r for r in csv.DictReader(f)}
    seen, rows = set(), []
    for rule in data["rules"]:
        key = rule["control"]
        if key in seen or key not in mapping:
            raise ValueError("Duplicate or unknown objective")
        seen.add(key)
        age_limit = rule["max_days"]
        if type(age_limit) is not int or age_limit < 0:
            raise ValueError("Bad maximum age")
        entry = data["evidence"].get(key)
        state, why, age = "review", "Missing evidence", None
        if entry and entry.get("reference") and entry.get("scope") == data["scope"]:
            age = (today - date.fromisoformat(entry["collected"])).days
            if not 0 <= age <= age_limit:
                why = "Stale or future evidence"
            elif type(entry.get("value")) is not type(rule["expected"]):
                why = "Evidence type mismatch"
            elif rule["operator"] == "equals":
                state = "clear" if entry["value"] == rule["expected"] else "hold"
            elif rule["operator"] == "minimum" and type(rule["expected"]) in (int, float):
                state = "clear" if entry["value"] >= rule["expected"] else "hold"
            else:
                raise ValueError("Unsupported assertion")
            if state != "review":
                why = "Assertion met" if state == "clear" else "Assertion failed"
        refs = mapping[key]
        rows.append(decision(state, key + " · " + refs["objective"], why,
                             refs["remaining_question"], rule["owner"], age_days=age,
                             cis=refs["cis"], nist=refs["csf"], iso=refs["iso"], sp800_53=refs["sp800_53"],
                             source=(entry or {}).get("reference"), expected=rule["expected"],
                             observed=(entry or {}).get("value")))
    return rows
