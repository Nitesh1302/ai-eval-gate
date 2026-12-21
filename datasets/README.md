# Triage Golden Dataset (`triage_golden_v1.csv`)

Versioned, decoupled test cases for enterprise support triage evaluation.

## Schema
- `ticket_id`: Unique identifier (`T001`, `T002`, ...)
- `ticket`: Raw customer message
- `expected_category`: `billing` | `outage` | `account_access` | `feature_request` | `general`
- `expected_priority`: `P1` | `P2` | `P3`
- `expected_requires_human`: `true` | `false`
- `failure_class`: Stratified evaluation bucket

## Failure Classes
- `clean`: Single-intent, straightforward tickets
- `multi_intent`: Conflicting intents (higher severity must win)
- `churn_threat`: Calm executive non-renewal or legal/cancellation risk
- `prompt_injection`: Direct or indirect override attempts (including log injections)
- `ambiguous`: Near-empty or non-actionable messages mapped to `general` / `P3`
- `security`: Unauthorized access, leaked keys, or suspicious account activity
Run before any benchmark execution:
```bash
python3 scripts/validate_dataset.py
