# Safety And Guardrails

Guardrails are not one feature. They are layered controls around inputs, tools,
state, outputs, and operations.

## Input Guardrails

- Detect prompt injection patterns.
- Validate user intent against the product policy.
- Ask for clarification when the task is ambiguous.
- Reject unsupported high-risk requests.

## Tool Guardrails

- Use an allowlist.
- Enforce read-only mode for analysis tools.
- Require approval for external side effects.
- Validate tool arguments before execution.
- Set timeouts, retry budgets, and maximum step counts.

## Data Guardrails

- Apply least-privilege access.
- Redact PII before logging.
- Store source metadata for retrieved documents.
- Separate raw data, processed data, and generated artifacts.

## Output Guardrails

- Require citations for grounded domains.
- Check final answers for policy violations.
- Add uncertainty when evidence is incomplete.
- Escalate instead of guessing in high-risk workflows.

## Operational Guardrails

- Monitor cost, latency, tool errors, and safety blocks.
- Review sampled traces.
- Track human overrides.
- Keep rollback paths and kill switches ready.

