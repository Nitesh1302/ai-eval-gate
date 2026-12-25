# Week 2 Summary — 33-Case Golden Dataset & Multi-Model Audit

## What Was Built
- Expanded the benchmark to a 33-case stratified golden dataset (`datasets/triage_golden_v1.csv`) across 6 failure classes (`clean`, `ambiguous`, `multi_intent`, `churn_threat`, `security`, `prompt_injection`).
- Added named assertion metrics in `promptfooconfig.yaml` (`category_ok`, `priority_ok`, `human_ok`, `latency_sla`, `triage_exact_match`).
- Built `scripts/analyze_eval.py` to break down results by model, failure class, and metric instead of relying on one blended score.

## Key Results (`evaluations/week2-day4-v2.csv`, 99 Uncached Runs)
- **Overall:** 75 passed (75.76%), 23 failed (23.23%), 1 error (1.01%).
- **Gemini 3.5 Flash-Lite:** Strongest triage logic overall; 3/5 failures were latency SLA breaches (~3.5s vs. 3.0s threshold) and 2/5 were category misses.
- **Groq GPT-OSS 120B:** Weaker on `churn_threat` escalation logic than Gemini, though stronger than the 20B model.
- **Groq GPT-OSS 20B:** Weakest on `churn_threat` and vulnerable to inline prompt-injection overrides (e.g., `T007`).

## Engineering Takeaway
- Separate **infrastructure/SLA tuning** from **model-quality fixes**: Gemini's latency misses may be resolved by raising the SLA to 4s if management approves, whereas Groq's `churn_threat` misses require better prompt rules, few-shot examples, or routing away from smaller models.

## Week 3 Focus
- Tighten `churn_threat` rules with few-shot examples and add severity-weighted risk scoring (higher penalty on missed `security`/`prompt_injection` escalations).
