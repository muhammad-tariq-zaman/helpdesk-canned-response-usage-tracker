"""Track canned-response usage from a CSV.

Usage: python3 main.py sample-responses.csv
The CSV holds: response_id, title, uses, last_used_days_ago. A
response is UNUSED when it has never been used, STALE when it was
last used more than 90 days ago, otherwise ACTIVE. Responses are
listed most used first. Rows with non-numeric counts are reported
and skipped.
"""
import argparse
import csv
import sys

STALE_DAYS = 90


def load_responses(path):
    responses = []
    skipped = 0
    with open(path, newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            try:
                uses = int(row["uses"])
                age = int(row["last_used_days_ago"])
            except (KeyError, TypeError, ValueError):
                skipped += 1
                continue
            responses.append({
                "response_id": row["response_id"], "title": row["title"],
                "uses": uses, "last_used_days_ago": age,
            })
    return responses, skipped


def status(response):
    if response["uses"] <= 0:
        return ("UNUSED", "never used")
    if response["last_used_days_ago"] > STALE_DAYS:
        return ("STALE", f"last used {response['last_used_days_ago']} days ago")
    return ("ACTIVE", f"last used {response['last_used_days_ago']} days ago")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", help="responses CSV file")
    args = parser.parse_args(argv)
    responses, skipped = load_responses(args.path)
    print(f"Canned response usage: {len(responses)} responses")
    for response in sorted(responses, key=lambda r: (-r["uses"], r["response_id"])):
        verdict, detail = status(response)
        print(f"{response['response_id']} {response['title']}: "
              f"{response['uses']} uses, {detail} - {verdict}")
    counts = {v: sum(1 for r in responses if status(r)[0] == v)
              for v in ("UNUSED", "STALE", "ACTIVE")}
    print(f"{counts['UNUSED']} unused, {counts['STALE']} stale, {counts['ACTIVE']} active.")
    if skipped:
        print(f"Skipped {skipped} row(s) with unreadable counts.", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
