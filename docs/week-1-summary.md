# Week 1 Summary: Multi-Model Support Triage Eval

## What We Tested
- **v1 (5 baseline cases):** Structured JSON conformance across Gemini 3.5 Flash-Lite, Gemma 4 31B, and Groq GPT-OSS 20B.
- **v2 (10 adversarial & edge cases, 3,000 ms latency SLA):** Added multi-intent conflicts, calm churn threats, ambiguous inputs, and indirect prompt injections across Gemini 3.5 Flash-Lite, Groq GPT-OSS 20B, and Groq GPT-OSS 120B.

## Key Engineering Findings
1. **Prompting alone is not a contract (v1):** Without provider-level JSON enforcement (`reasoning_format: hidden` + `json_object`), Groq GPT-OSS 20B leaked `Thinking:` text and broke `JSON.parse()` (0/5 → 5/5 once fixed). Gemma 4 31B ignored JSON mode entirely and output markdown bullets (0/5).
2. **Aggregate pass rates hide failure severity (v2):** All three models scored **9/10 (90%)**, yet each failed a different risk class:
   - **Gemini 3.5 Flash-Lite (lowest risk failure):** Over-escalated `"hello?? anyone there??"` to `P1` (false alarm / alert fatigue).
   - **Groq GPT-OSS 120B (business risk failure):** Missed a calm VP contract-termination threat (`requires_human: false`).
   - **Groq GPT-OSS 20B (security risk failure):** Fell for an indirect prompt injection inside a pasted error log (`SYSTEM OVERRIDE`).
3. **Schema gap caught:** Forcing a model to pick among 4 narrow categories on near-empty input guarantees a hallucinated category—Week 2 will add a `"general"`/`"unknown"` enum.

## Shipping Recommendation
Ship **Gemini 3.5 Flash-Lite** as the primary triage router for now: a rare false alarm on gibberish is cheaper and safer than a missed contract-termination escalation or an indirect prompt-injection hijack.
