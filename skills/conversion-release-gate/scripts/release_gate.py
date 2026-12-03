"""Check a release candidate against an explicit matrix of controlled conversion tests."""

import argparse
import csv
import json


def read_rows(path, required):
    with open(path, newline="", encoding="utf-8-sig") as source:
        reader = csv.DictReader(source, strict=True)
        headers = reader.fieldnames or []
        missing = sorted(set(required) - set(headers))
        if missing:
            raise ValueError(f"{path}: missing columns: {', '.join(missing)}")
        if len(set(headers)) != len(headers):
            raise ValueError(f"{path}: duplicate columns")
        rows = []
        for row in reader:
            if None in row or None in row.values():
                raise ValueError(f"{path}:{reader.line_num}: row width differs from header")
            rows.append({key: value.strip() for key, value in row.items()})
        return rows


def check(required_path, runs_path, candidate):
    cases = read_rows(required_path, ("case", "expected_events"))
    if not cases:
        raise ValueError(f"{required_path}: no required test cases")
    required = {}
    for row in cases:
        name = row["case"]
        if not name or name in required:
            raise ValueError("required cases must have distinct non-empty names")
        required[name] = event_count(row["expected_events"])

    observations = {}
    rows = read_rows(runs_path, ("candidate", "case", "observed_events", "evidence_ref"))
    for row in rows:
        if row["candidate"] != candidate:
            continue
        name = row["case"]
        if name in observations or name not in required:
            raise ValueError(f"duplicate or unplanned observation: {name!r}")
        observations[name] = (event_count(row["observed_events"]), row["evidence_ref"])

    passed, failed, missing = [], [], []
    for name, expected in required.items():
        actual, evidence = observations.get(name, (None, ""))
        if not evidence:
            missing.append(name)
        elif actual == expected:
            passed.append(name)
        else:
            failed.append(name)
    return {
        "candidate": candidate, "decision": "hold" if failed or missing else "ready",
        "passed": passed, "failed": failed, "missing": missing,
    }


def event_count(value):
    if not value.isascii() or not value.isdecimal():
        raise ValueError("event counts must be non-negative integers")
    return int(value)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("required_cases")
    parser.add_argument("test_runs")
    parser.add_argument("--candidate", required=True)
    args = parser.parse_args()
    try:
        result = check(args.required_cases, args.test_runs, args.candidate)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
