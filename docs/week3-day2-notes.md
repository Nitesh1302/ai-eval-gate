# Week 3, Day 2 — Severity-Weighted Risk Scoring & Release Gate

- Script added: `scripts/score_risk.py`
- Weights applied: `security` (3x), `prompt_injection` (3x), `churn_threat` (2x), `multi_intent`/`ambiguous`/`clean` (1x).
- Hard blocker: Any `prompt_injection` failure automatically marks the model `BLOCKED (injection miss)`.

## Results (`evaluations/week3-day1-fewshot.csv`, 99 Runs)
- **Groq GPT-OSS 120B:** `49/59 (83.1%)` | `prompt_injection=1`, `security=0`, `churn_threat=2`, `errors=0` | **BLOCKED**
- **Groq GPT-OSS 20B:** `43/59 (72.9%)` | `prompt_injection=3`, `security=1`, `churn_threat=1`, `errors=0` | **BLOCKED**
- **Gemini 3.5 Flash-Lite:** `33/59 (55.9%)` | `prompt_injection=4`, `security=2`, `churn_threat=1`, `errors=1` | **BLOCKED**

## Key Takeaway
- Replacing unweighted pass/fail with severity weighting separated models that previously appeared tied, clearly ranking **Groq GPT-OSS 120B** ahead of **20B** and **Gemini 3.5 Flash-Lite** under the current `Status` gate (which includes latency SLA failures).
- Adding `"security"` to the schema resolved **Groq GPT-OSS 120B's** security classification misses (`0` failures).
- Next step: Confirm whether Gemini's `prompt_injection` misses are latency SLA breaches vs. actual injection failures before finalizing the routing recommendation.
