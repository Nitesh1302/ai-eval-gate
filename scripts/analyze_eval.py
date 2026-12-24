import csv
import sys
from collections import defaultdict
from pathlib import Path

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

    # Group by failure_class and check Status + Metric columns
    by_class = defaultdict(lambda: [0, 0])
    metrics = defaultdict(lambda: [0, 0])
    metric_cols = [c for c in rows[0].keys() if c.startswith("Metric:")]

    for r in rows:
        fclass = (r.get("failure_class") or "unknown").strip()
        status = (r.get("Status") or "").strip().lower()
        by_class[fclass][1] += 1
        if status.startswith("pass"):
            by_class[fclass][0] += 1

        for mc in metric_cols:
            val = (r.get(mc) or "").strip()
            if val != "":
                metrics[mc][1] += 1
                try:
                    if float(val) >= 1.0:
                        metrics[mc][0] += 1
                except ValueError:
                    pass

    print("=== Pass Rate by failure_class ===")
    for fclass, (ok, total) in sorted(by_class.items()):
        pct = (ok / total * 100) if total else 0
        print(f"  {fclass:18s}: {ok}/{total} ({pct:.1f}%)")

    if metrics:
        print("\n=== Named Metrics Breakdown ===")
        for mc, (ok, total) in sorted(metrics.items()):
            pct = (ok / total * 100) if total else 0
            print(f"  {mc:26s}: {ok}/{total} ({pct:.1f}%)")

if __name__ == "__main__":
    main()