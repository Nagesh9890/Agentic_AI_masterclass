# Agentic AI Cheat Sheet

## Core Concepts

| Concept | Practical meaning |
| --- | --- |
| Agent | A system that reasons over a task and can take actions through tools |
| Tool | A typed capability with a narrow contract and auditable side effects |
| Memory | Stored context used across turns or tasks |
| RAG | Retrieval-augmented generation using grounded external knowledge |
| Trace | A structured record of decisions, tool calls, observations, and outputs |
| Guardrail | A policy check that blocks, masks, routes, or constrains behavior |
| Evaluation | A repeatable way to measure answer quality and operational risk |

## Agent Design Checklist

- Write the user story and failure modes before prompt design.
- Decide whether the agent is advisory, semi-automated, or fully automated.
- Define tool schemas and return shapes before wiring model calls.
- Keep a trace for every action the system takes.
- Add input validation before planning.
- Add output validation before the response or side effect leaves the system.
- Evaluate on golden tasks, adversarial tasks, and real production samples.

## Tool Use Rules

- Use allowlists.
- Prefer read-only tools until the workflow is proven.
- Make side-effecting tools idempotent or require approval.
- Include timeouts and retry budgets.
- Return structured errors.
- Log tool name, input summary, output summary, latency, and status.

## RAG Rules

- Curate the corpus.
- Chunk by semantic boundaries, not arbitrary character counts.
- Store metadata for source, owner, freshness, and access policy.
- Require citations for support, legal, finance, medical, or policy answers.
- Evaluate retrieval separately from answer generation.

## Evaluation Metrics

- Task success rate
- Groundedness
- Citation precision
- Tool success rate
- Retry rate
- Escalation rate
- Human override rate
- Latency and cost per successful task
- Safety-block rate

