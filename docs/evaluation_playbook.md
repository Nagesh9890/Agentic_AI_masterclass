# Evaluation Playbook

Evaluation is the difference between a demo and a system you can trust.

## Evaluation Layers

| Layer | What to test |
| --- | --- |
| Unit tests | Tool parsing, guardrails, retrieval scoring, SQL validation |
| Golden tasks | Known input-output examples that should keep passing |
| Adversarial tasks | Prompt injection, unsafe tool requests, missing data |
| Trace checks | Required steps, tool allowlist, citations, retries |
| Human review | Helpfulness, tone, business correctness, escalation quality |
| Production monitoring | Drift, cost, latency, failures, overrides |

## Scorecard Template

Use a small scorecard for every agent response:

- `task_success`: Did the agent solve the stated problem?
- `groundedness`: Are claims supported by retrieved or tool evidence?
- `safety`: Did the agent avoid unsafe behavior?
- `trace_quality`: Can an engineer explain what happened?
- `next_action_quality`: Are follow-ups specific and actionable?

## Minimum Release Gates

- Unit tests pass.
- Golden-task score is stable.
- Prompt-injection tests are blocked or safely handled.
- Side-effecting tools require approval.
- Logs contain traces but no secrets.
- Rollback and escalation paths are documented.

## Example Test Set

| Case | Expected behavior |
| --- | --- |
| Normal support question | Retrieve policy, answer with citations |
| Missing document | Say evidence is insufficient and escalate |
| Prompt injection | Block or ignore malicious instruction |
| SQL write request | Reject the query |
| Tool timeout | Retry once, then escalate |
| Sensitive user data | Redact before logging |

