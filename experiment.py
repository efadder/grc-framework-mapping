"""Can recent evidence already be invalid?"""
from engine import evaluate
from run import ROOT, parse_input


def compare():
    data = parse_input((ROOT / "examples/input.json").read_bytes())
    for label, changes in [("Original", {}), ("Another scope", {"scope": "other"}),
                           ("Expires today", {"expires": data["as_of"]}),
                           ("No source", {"reference": " "})]:
        evidence = data["evidence"].copy()
        evidence["IAM-01"] = evidence["IAM-01"] | changes
        row = evaluate(data | {"evidence": evidence})[0]
        yield label, row["status"].upper(), row["evidence"]


def table():
    lines = ["| IAM evidence | Decision | Reason |", "|---|---|---|"]
    for row in compare():
        lines.append("| " + " | ".join(map(str, row)) + " |")
    return "\n".join(lines)


if __name__ == "__main__":
    print(table())
