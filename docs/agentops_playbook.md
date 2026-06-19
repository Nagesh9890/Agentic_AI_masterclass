# AgentOps Playbook

AgentOps is the operating discipline for agents in production. It combines
observability, evaluation, deployment controls, and incident response.

## What To Log

- request id
- user intent summary
- guardrail decisions
- selected plan
- tool calls and statuses
- retrieved document ids
- final answer checksum or summary
- evaluation score
- escalation reason

Do not log secrets, raw credentials, or unnecessary personal data.

## Dashboards

Start with these panels:

- total tasks
- successful tasks
- failed tasks
- escalated tasks
- average latency
- cost per successful task
- top tool errors
- safety blocks by policy
- human override rate

## Deployment Pattern

1. Offline evaluation.
2. Internal shadow mode.
3. Read-only beta.
4. Human-approved actions.
5. Limited automation.
6. Full automation only after strong evidence.

## Incident Response

When an agent fails:

1. Freeze the trace and inputs.
2. Identify whether the failure came from retrieval, planning, tool execution,
   memory, policy, or output generation.
3. Add a regression test.
4. Patch the smallest failing component.
5. Re-run golden and adversarial tests.
6. Communicate the fix and residual risk.

