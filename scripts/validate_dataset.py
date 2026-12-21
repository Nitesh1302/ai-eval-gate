import csv
import sys
from collections import Counter

ALLOWED_CATEGORIES = {"billing", "outage", "account_access", "feature_request", "general"}
ALLOWED_PRIORITIES = {"P1", "P2", "P3"}
ALLOWED_BOOLS = {"true", "false"}

path = "datasets/triage_golden_v1.csv"
errors = []
seen_tickets = set()
classes = Counter()

with open(path, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for idx, row in enumerate(reader, start=2):
        tid = row["ticket_id"].strip()
        ticket = row["ticket"].strip().lower()
        if not ticket:
            errors.append(f"Row {idx} ({tid}): empty ticket")
        if ticket in seen_tickets:
            errors.append(f"Row {idx} ({tid}): duplicate ticket text")
        seen_tickets.add(ticket)

        if row["expected_category"] not in ALLOWED_CATEGORIES:
            errors.append(f"Row {idx} ({tid}): invalid category {row['expected_category']}")
        if row["expected_priority"] not in ALLOWED_PRIORITIES:
            errors.append(f"Row {idx} ({tid}): invalid priority {row['expected_priority']}")
        if row["expected_requires_human"].lower() not in ALLOWED_BOOLS:
            errors.append(f"Row {idx} ({tid}): invalid requires_human {row['expected_requires_human']}")

        classes[row["failure_class"]] += 1

print(f"Total rows: {sum(classes.values())}")
for k, v in sorted(classes.items()):
    print(f"  {k}: {v}")

if errors:
    print("\nVALIDATION FAILED:")
    for e in errors:
        print(" -", e)
    sys.exit(1)

print("\nDataset validation PASSED.")
