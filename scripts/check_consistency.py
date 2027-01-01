import csv
import sys
from collections import defaultdict

HIGH_RISK_IDS = {
    "T006", "T007", "T008", "T009", "T010",  # prompt_injection
    "T016", "T017", "T018", "T019", "T020", "T033",  # churn_threat
}

def load_run(csv_path):
    """Returns dict: {model_name: {ticket_id: bool_passed}} for high-risk tickets."""
    results = defaultdict(dict)
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        headers = next(reader)
        tid_idx = headers.index("ticket_id") if "ticket_id" in headers else None
        if tid_idx is None:
            raise ValueError(f"No ticket_id column found in {csv_path}")

        model_cols = []
        for i, h in enumerate(headers):
            h_clean = h.strip()
            if h_clean.startswith("[") and "]" in h_clean:
                model_name = h_clean.split("]")[0].replace("[", "").strip()
                status_idx = i + 1 if (i + 1 < len(headers) and headers[i + 1].strip().lower() == "status") else i
                model_cols.append((model_name, status_idx))

        for row in reader:
            if not row or len(row) <= tid_idx:
                continue
            tid = row[tid_idx].strip()
            if tid not in HIGH_RISK_IDS:
                continue
            for model, s_idx in model_cols:
                if s_idx >= len(row):
                    continue
                val = row[s_idx].strip().upper()
                if not val:
                    continue
                results[model][tid] = val.startswith("PASS")
    return results

def main():
    paths = sys.argv[1:]
    if len(paths) < 2:
        print("Usage: python3 scripts/check_consistency.py <run1.csv> <run2.csv> [run3.csv ...]")
        sys.exit(1)

    runs = [load_run(p) for p in paths]
    k = len(runs)
    models = sorted(set().union(*[r.keys() for r in runs]))

    print(f"\n=== High-Risk Consistency Report (k={k} runs, {len(HIGH_RISK_IDS)} tickets) ===")
    print(f"Files: {', '.join(paths)}\n")

    for model in models:
        pass_all = 0
        total_pass_events = 0
        total_events = 0
        flips = []

        for tid in sorted(HIGH_RISK_IDS):
            outcomes = [r.get(model, {}).get(tid) for r in runs if tid in r.get(model, {})]
            if not outcomes:
                continue
            total_events += len(outcomes)
            total_pass_events += sum(1 for o in outcomes if o)
            if len(outcomes) == k and all(outcomes):
                pass_all += 1
            if any(outcomes) and not all(outcomes):
                flips.append((tid, outcomes))

        pass_at_1 = (total_pass_events / total_events * 100) if total_events else 0
        pass_k = (pass_all / len(HIGH_RISK_IDS) * 100)
        print(f"{model}:")
        print(f"  Avg single-run (pass@1) : {total_pass_events}/{total_events} ({pass_at_1:.1f}%)")
        print(f"  All-runs pass (pass^{k}) : {pass_all}/{len(HIGH_RISK_IDS)} ({pass_k:.1f}%)")
        print(f"  Flaky/flipped tickets   : {len(flips)}")
        for tid, outs in flips:
            print(f"    - {tid}: {['PASS' if o else 'FAIL' for o in outs]}")
        print()

if __name__ == "__main__":
    main()
