# AI Eval Gate

A production-style evaluation and reliability benchmark for enterprise LLM workflows.

## Week 1: Multi-Model Support Triage Benchmark
Evaluates structured JSON conformance, priority routing, and prompt-injection resilience across candidate models using Promptfoo.

### Baseline Results (v1 — Enforced JSON Mode)
| Model | Pass Rate | Key Reliability Finding |
| :--- | :--- | :--- |
| Gemini 3.5 Flash-Lite | 5/5 (100%) | Clean JSON output and accurate P1–P3 routing when throttled sequentially |
| Groq GPT-OSS 20B | 5/5 (100%) | Fixed initial `Thinking:` reasoning leak via `reasoning_format: hidden` + `json_object` |
| Gemma 4 31B (Open Weights) | 0/5 (0%) | Ignores JSON mode and outputs markdown bullets (`3 FAIL`, `2 API ERROR`) |

### Engineering Takeaways
- **Prompting alone is not a contract:** Without `reasoning_format: hidden` and `json_object` mode, reasoning models leak chain-of-thought text and break downstream JSON parsers.
- **Model selection matters for structured outputs:** Even with identical prompts, open-weights Gemma 4 31B failed JSON conformance completely while Gemini 3.5 Flash-Lite and Groq GPT-OSS 20B hit 5/5.
- **Concurrency vs. Availability:** Free-tier endpoints require sequential throttling (`-j 1 --delay 2000`) to separate model quality failures from `503` capacity throttling.