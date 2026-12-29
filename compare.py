"""Price two published rate cards for the same customers. Python 3.10+, no network."""

import json
import sys
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

EXAMPLE = Path(__file__).with_name("render.json")


def integer(value, label, low=0, high=1_000_000):
    if type(value) is not int or not low <= value <= high:
        raise ValueError(f"{label} must be an integer between {low} and {high}")
    return value


def label(value, maximum):
    if not isinstance(value, str) or not value.strip() or len(value) > maximum or not value.isprintable():
        raise ValueError(f"Expected a label of 1 to {maximum} printable characters")
    return value


def fields(item, required, optional=""):
    keys = set(required.split())
    if not isinstance(item, dict) or not keys <= set(item) <= keys.union(optional.split()):
        suffix = f" (optional: {optional})" if optional else ""
        raise ValueError(f"Expected fields: {required}{suffix}")


def citation(value):
    link = label(value, 2048)
    source = urlsplit(link)
    # Only check the shape of the citation. No request is made to the host.
    if (
        source.scheme != "https"
        or not source.hostname
        or source.port == 0
        or source.netloc.endswith(":")
        or source.username is not None
        or any(ch.isspace() or ch == "\\" for ch in link)
    ):
        raise ValueError("Cite an HTTPS URL without credentials or spaces")


def day(value):
    parsed = date.fromisoformat(label(value, 10))
    if parsed.isoformat() != value:
        raise ValueError("Use YYYY-MM-DD dates")
    return parsed


def load(path=EXAMPLE):
    with open(path, encoding="utf-8") as f:
        case = json.load(f)
    fields(case, "service unit review_percent terms profiles")
    label(case["service"], 32)
    label(case["unit"], 16)
    integer(case["review_percent"], "review_percent", 1, 100)
    if not isinstance(case["terms"], list) or not isinstance(case["profiles"], list):
        raise ValueError("Use lists for terms and profiles")
    if len(case["terms"]) < 2 or not case["profiles"]:
        raise ValueError("Provide at least two dated offers and one profile")
    previous = date.min
    for term in case["terms"]:
        fields(
            term,
            "as_of checked_on plan applies_to base_cents seat_cents max_seats included block_units block_cents source",
            "usage_source",
        )
        effective = day(term["as_of"])
        if effective <= previous:
            raise ValueError("Use YYYY-MM-DD dates in increasing order")
        previous = effective
        day(term["checked_on"])
        label(term["applies_to"], 120)
        label(term["plan"], 26)
        citation(term["source"])
        if "usage_source" in term:
            citation(term["usage_source"])
        for key in ("base_cents", "seat_cents", "included"):
            integer(term[key], key)
        integer(term["block_units"], "block_units", low=1)
        if term["block_cents"] is not None:
            integer(term["block_cents"], "block_cents")
        if term["max_seats"] is not None:
            integer(term["max_seats"], "max_seats", low=1)
    for customer in case["profiles"]:
        fields(customer, "seats units")
        integer(customer["seats"], "seats", low=1)
        integer(customer["units"], "units")
    return case


def in_plan(term, seats):
    return term["max_seats"] is None or seats <= term["max_seats"]


def overage(term, units):
    extra = max(units - term["included"], 0)
    if not extra:
        return 0
    if term["block_cents"] is None:
        return None
    size = term["block_units"]
    return ((extra + size - 1) // size) * term["block_cents"]


def monthly(term, seats, units):
    variable = overage(term, units)
    if variable is None or not in_plan(term, seats):
        return None
    return term["base_cents"] + seats * term["seat_cents"] + variable


def compare(case):
    earlier, later = case["terms"][-2:]
    results = []
    for profile in case["profiles"]:
        seats, units = profile["seats"], profile["units"]
        before, after = (monthly(term, seats, units) for term in (earlier, later))
        delta, decision = None, "check rate"
        if not all(in_plan(t, seats) for t in (earlier, later)):
            decision = "seat limit"
        elif before is not None and after is not None:
            delta = after - before
            decision = "review" if delta and 100 * abs(delta) >= before * case["review_percent"] else "quiet"
        results.append(
            dict(
                seats=seats,
                units=units,
                before_cents=before,
                after_cents=after,
                change_cents=delta,
                decision=decision,
            )
        )
    return dict(
        service=case["service"],
        unit=case["unit"],
        review_percent=case["review_percent"],
        earlier=earlier,
        later=later,
        results=results,
    )


if __name__ == "__main__":
    if len(sys.argv) > 2:
        sys.exit("Usage: python3 compare.py [case.json]")
    try:
        print(json.dumps(compare(load(sys.argv[1] if len(sys.argv) == 2 else EXAMPLE)), indent=2))
    except (OSError, ValueError, KeyError, TypeError) as e:
        sys.exit(f"Check the input file. {e}")
