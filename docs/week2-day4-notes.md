# Week 2, Day 4 — Per-Model Check & v2 Run Notes

- Raw CSV analyzed: evaluations/week2-day4-v2.csv (75 passed, 23 failed, 1 error across 99 runs)
- What I noticed before updating the script: pooled output showed churn_threat at 0/6 and prompt_injection at 4/5.
- Per-model findings:
  - Gemini 3.5 Flash-Lite: 5 total failures — 3/5 were latency SLA breaches (~3.5s vs. 3.0s threshold), and 2/5 were category-recognition misses.
  - Groq GPT-OSS 120B: Weak on churn_threat (better than 20B, still trailing quality expectations).
  - Groq GPT-OSS 20B: Weakest on churn_threat accuracy.
- Biggest surprise / 1 error check: Latency failures on Gemini are an SLA/tuning issue, whereas churn_threat failures on Groq are a model/prompt quality issue.
- Key takeaway: Retry will not help in Groq GPT model as prompt rule and few-shots examples will help improving it and on the other hand, if gemini SLA latency threshold increasing to 4 sec will make it a better choice if approved by management, so this is a great understanding behind the scene.
