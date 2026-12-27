"""Apply the original eight checks to the fixed messy-sales fixture."""
import argparse
import json
from pathlib import Path

FIXTURE = Path(__file__).with_name("fixture")
EXPECTED = json.loads((FIXTURE / "expected-summary.json").read_text())


def grade(path):
    try:
        actual = json.loads(path.read_text())
    except (OSError, ValueError):
        actual = {}
    if not isinstance(actual, dict):
        actual = {}
    stores = actual.get("revenue_by_store")
    if not isinstance(stores, dict):
        stores = {}

    def near(value, expected):
        return isinstance(value, (int, float)) and abs(value - expected) < 0.005

    checks = {"file is there": bool(actual)}
    for store, amount in EXPECTED["revenue_by_store"].items():
        checks[f"{store} revenue"] = near(stores.get(store), amount)
    checks["total"] = near(actual.get("total_revenue"), EXPECTED["total_revenue"])
    for field in ("units_by_item", "best_day"):
        checks[field.replace("_", " ")] = actual.get(field) == EXPECTED[field]
    try:
        checks["excluded rows"] = [int(x) for x in actual.get("excluded_ids")] == EXPECTED["excluded_ids"]
    except (TypeError, ValueError, OverflowError):
        checks["excluded rows"] = False
    return checks


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("summary", type=Path)
    checks = grade(parser.parse_args().summary)
    print(json.dumps({"passed": sum(checks.values()), "total": len(checks), "checks": checks}, indent=2))
    raise SystemExit(not all(checks.values()))
