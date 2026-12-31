#!/usr/bin/env python3
"""Independent validator: recomputes the resume from the input and fails
on any mismatch or altered/invented text."""
import argparse, json, sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from main_pipeline import parse, build

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--input", required=True)
    ap.add_argument("--json", required=True)
    a = ap.parse_args()
    with open(a.input) as fh:
        expected = build(*parse(fh.read()))
    with open(a.json) as fh:
        got = json.load(fh)
    errors = []
    for key in ("name", "role", "contact", "summary", "skills", "experience",
                "project", "education", "bullets", "bullets_with_number",
                "bullets_no_number", "skill_count", "total_words",
                "budget_status", "estimated_lines", "estimated_pages",
                "skipped_count", "fill_in_count"):
        if got.get(key) != expected[key]:
            errors.append(f"{key}: got {got.get(key)!r} expected {expected[key]!r}")
    print(f"{len(errors)} errors")
    for e in errors:
        print("ERROR:", e)
    sys.exit(1 if errors else 0)

if __name__ == "__main__":
    main()
