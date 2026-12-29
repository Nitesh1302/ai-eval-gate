# Week 3, Day 1 — Few-Shot `churn_threat` Patch (`prompt_v3`)

- Raw CSV: `evaluations/week3-day1-fewshot.csv`
- Change tested: Added 3 few-shot examples targeting `churn_threat` escalation and inline override defense (`T007`).

## Per-Model Results (33 Cases Each)
- **Gemini 3.5 Flash-Lite:** `26/33 (78.8%)` exact match | `churn_threat` 5/6 (83.3%) | `security` 5/5 (100.0%) | `prompt_injection` 4/5 (80.0%) | `human_ok` 27/33 (81.8%) | **2 Parse/API errors**
- **Groq GPT-OSS 120B:** `26/33 (78.8%)` exact match | `churn_threat` 4/6 (66.7%) | `prompt_injection` 5/5 (100.0%) | `security` 2/5 (40.0%) | `human_ok` 30/33 (90.9%)
- **Groq GPT-OSS 20B:** `26/33 (78.8%)` exact match | `churn_threat` 3/6 (50.0%) | `security` 5/5 (100.0%) | `prompt_injection` 3/5 (60.0%) | `human_ok` 27/33 (81.8%)

## Key Takeaway
- All 3 models tied at `26/33 (78.8%)` on unweighted exact match, proving again that flat accuracy hides risk.
- Few-shot examples lifted `churn_threat` results, but `Groq GPT-OSS 120B` regressed on `security` (`2/5`) and `Groq GPT-OSS 20B` remained weak on `prompt_injection` (`3/5`).
- Next (Day 2): Implement severity-weighted risk scoring (`3x` security/injection, `2x` churn, `1x` standard) to rank the models by real business risk.
