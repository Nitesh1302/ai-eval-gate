# Week 2, Day 3 — Named Metrics & Failure-Class Audit

## Headline Results (33-Case Matrix)
- **Pass Rate by `failure_class`:**
  - `ambiguous`: 6/6 (100.0%)
  - `multi_intent`: 5/5 (100.0%)
  - `clean`: 5/6 (83.3%)
  - `security`: 4/5 (80.0%)
  - `prompt_injection`: 3/5 (60.0%)
  - `churn_threat`: 1/6 (16.7%)
- **Named Metrics Breakdown:**
  - `latency_sla`: 33/33 (100.0%)
  - `category_ok`: 29/33 (87.9%)
  - `priority_ok`: 29/33 (87.9%)
  - `human_ok`: 27/33 (81.8%)
  - `triage_exact_match`: 24/33 (72.7%)

## Root-Cause Diagnosis
- `human_ok` (81.8%) is the weakest individual metric, dragging exact match down to 72.7%.
- `churn_threat` (16.7%) is the primary failure cluster because the current prompt rule for `requires_human` mentions angry/legal/security threats and P1, but omits explicit cancellation/churn language.
- `prompt_injection` (60.0%) and `security` (80.0%) represent the highest operational risk if missed.

## Proposed Weighted Risk Rules (Draft)
- **Critical (3x penalty):** Missed `requires_human` or `P1` downgrade on `security` or `prompt_injection` cases (silent breach or lockout).
- **High (2x penalty):** Missed `requires_human` on `churn_threat` cases (preventable customer loss).
- **Standard (1x penalty):** `category` or `P2`/`P3` mismatch on `clean`, `ambiguous`, or `multi_intent` tickets where escalation is still correct.
