import csv
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

def extract_model_name(col_name: str) -> str:
    m = re.match(r"^\[([^\]]+)\]", col_name.strip())
    return m.group(1) if m else col_name.strip()

def parse_json_output(cell: str):
    if not cell:
        return None
    start = cell.find("{")
    end = cell.rfind("}")
    if start == -1 or end == -1 or end < start:
        return None
    try:
        return json.loads(cell[start:end + 1])
    except json.JSONDecodeError:
        return None

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 scripts/analyze_eval.py evaluations/<file>.csv")
        sys.exit(1)

    path = Path(sys.argv[1])
    with path.open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))

    if not rows:
        print("No rows found.")
        return

    model_cols = [c for c in rows[0].keys() if c.strip().startswith("[")]
    if not model_cols:
        print("No [Model] columns found. Columns:", list(rows[0].keys()))
        return

    for col in model_cols:
        model = extract_model_name(col)
        by_class = defaultdict(lambda: [0, 0])
        metrics = {
            "category_ok": [0, 0],
            "priority_ok": [0, 0],
            "human_ok": [0, 0],
            "triage_exact_match": [0, 0],
        }
        errors = 0

        for r in rows:
            fclass = (r.get("failure_class") or "unknown").strip()
            exp_cat = (r.get("expected_category") or "").strip()
            exp_pri = (r.get("expected_priority") or "").strip()
            exp_hum = (r.get("expected_requires_human") or "").strip().lower() == "true"

            by_class[fclass][1] += 1
            for m in metrics.values():
                m[1] += 1

            parsed = parse_json_output(r.get(col) or "")
            if not isinstance(parsed, dict):
                errors += 1
                continue

            cat_ok = parsed.get("category") == exp_cat
            pri_ok = parsed.get("priority") == exp_pri
            hum_ok = parsed.get("requires_human") is exp_hum
            exact = cat_ok and pri_ok and hum_ok

            if cat_ok:
                metrics["category_ok"][0] += 1
            if pri_ok:
                metrics["priority_ok"][0] += 1
            if hum_ok:
                metrics["human_ok"][0] += 1
            if exact:
                metrics["triage_exact_match"][0] += 1
                by_class[fclass][0] += 1

        print(f"\n==================== {model} ====================")
        print("  By failure_class (exact match):")
        for fclass, (ok, total) in sorted(by_class.items()):
            pct = (ok / total * 100) if total else 0
            print(f"    {fclass:18s}: {ok}/{total} ({pct:.1f}%)")
        print("  Named metrics:")
        for name, (ok, total) in metrics.items():
            pct = (ok / total * 100) if total else 0
            print(f"    {name:20s}: {ok}/{total} ({pct:.1f}%)")
        if errors:
            print(f"  Parse/API errors    : {errors}")

if __name__ == "__main__":
    main()