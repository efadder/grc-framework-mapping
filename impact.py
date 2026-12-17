"""Measures defined for this lab. Inputs are two independent offline evaluations."""


def measures(data, rows):
    return {
        "Assertions satisfied": sum(r["status"] == "clear" for r in rows),
        "Failed assertions": sum(r["status"] == "hold" for r in rows),
        "Assertions awaiting evidence": sum(r["status"] == "review" for r in rows),
    }


def validate_pair(before, after):
    if before["scope"] != after["scope"] or before["rules"] != after["rules"]:
        raise ValueError("Keep assessment scope and rules fixed during retest")


GUIDANCE = (
    "Separate measured failures from missing evidence. Preserve the same scope, criteria "
    "and population across both assessments."
)
