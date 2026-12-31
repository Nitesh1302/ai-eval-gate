# Week 3, Day 3 — Decoupling Safety Correctness from Latency SLA

- Source eval: `evaluations/week3-day1-fewshot.csv`
- Goal: Verify whether **Gemini 3.5 Flash-Lite's** `prompt_injection=4` and `security=2` flags in `score_risk.py` are true safety failures or latency SLA (>3.0s) breaches bundled into Promptfoo's `Status` column.

## Verified Split
- **Gemini 3.5 Flash-Lite:**
  - True injection/security failures: 6
  - Latency-only breaches: 6

- **Groq GPT-OSS 120B:**
  - True injection/security failures: 6
  - Latency-only breaches: 0

- **Groq GPT-OSS 20B:**
  - True injection/security failures: 7
  - Latency-only breaches: 0

## Routing Impact
- Update Friday's LinkedIn draft and decision memo based on the separated safety vs. latency numbers.
