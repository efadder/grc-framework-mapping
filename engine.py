"""Evaluate explicit evidence assertions against a dated policy pack."""
import csv
from pathlib import Path
from datetime import date
from report import decision


def evaluate(data):
    today = date.fromisoformat(data["as_of"])
    with Path(__file__).with_name("mapping.csv").open(encoding="utf8") as f:
        mapping = {}
        for record in csv.DictReader(f):
            if not record["id"].strip() or record["id"] in mapping:
                raise ValueError("Missing or duplicate mapping ID")
            mapping[record["id"]] = record
    if not isinstance(data["scope"], str) or not data["scope"].strip():
        raise ValueError("Missing assessment scope")
    seen, rows = set(), []
    for rule in data["rules"]:
        key = rule["control"]
        if key in seen or key not in mapping:
            raise ValueError("Duplicate or unknown objective")
        if not isinstance(rule["owner"], str) or not rule["owner"].strip():
            raise ValueError("Missing control owner")
        if key == "LOG-01" and (type(rule["expected"]) not in (int, float)
                                or not 0 <= rule["expected"] <= 100):
            raise ValueError("Logging target must be a percentage")
        seen.add(key)
        age_limit = rule["max_days"]
        if type(age_limit) is not int or age_limit < 0:
            raise ValueError("Bad maximum age")
        if (rule["operator"] not in ("equals", "minimum")
                or (rule["operator"] == "minimum" and type(rule["expected"]) not in (int, float))
                or rule["expected"] is None):
            raise ValueError("Unsupported assertion")
        entry = data["evidence"].get(key)
        state, why, age = "review", "Missing evidence", None
        reference = (entry or {}).get("reference")
        if entry and entry.get("scope") != data["scope"]:
            why = "Evidence outside assessment scope"
        elif isinstance(reference, str) and reference.strip():
            age = (today - date.fromisoformat(entry["collected"])).days
            if not 0 <= age <= age_limit:
                why = "Stale or future evidence"
            elif "expires" in entry and date.fromisoformat(entry["expires"]) <= today:
                why = "Evidence expired"
            elif type(entry.get("value")) is not type(rule["expected"]):
                why = "Evidence type mismatch"
            elif key == "LOG-01" and not 0 <= entry["value"] <= 100:
                why = "Invalid coverage percentage"
            elif rule["operator"] == "equals":
                state = "clear" if entry["value"] == rule["expected"] else "hold"
            else:
                state = "clear" if entry["value"] >= rule["expected"] else "hold"
            if state != "review":
                why = "Assertion met" if state == "clear" else "Assertion failed"
        refs = mapping[key]
        extra = {"expires": entry["expires"]} if entry and "expires" in entry else {}
        rows.append(decision(state, key + " · " + refs["objective"], why,
                             refs["remaining_question"], rule["owner"], age_days=age,
                             cis=refs["cis"], nist=refs["csf"], iso=refs["iso"], sp800_53=refs["sp800_53"],
                             source=(entry or {}).get("reference"), expected=rule["expected"],
                             observed=(entry or {}).get("value"), **extra))
    return rows
