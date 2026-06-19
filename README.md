# Agentic AI Masterclass

A professional, offline-first masterclass for building reliable Agentic AI
systems. The repository focuses on the engineering patterns behind agents:
planning, tool use, retrieval, memory, guardrails, evaluation, observability,
and production handoff.

The examples run locally with the Python standard library. No API keys are
required. A deterministic local text synthesizer is used so the projects are
repeatable in tests and CI.

## What You Will Build

| Project | What it teaches | Main artifact |
| --- | --- | --- |
| `01_tool_using_research_agent` | Tool contracts, allowlists, planning traces, evaluation | Research agent with search and calculator tools |
| `02_rag_support_agent` | RAG, citations, support workflows, grounded responses | Support agent with a small knowledge base |
| `03_multi_agent_planner_executor` | Planner, executor, reviewer roles | Multi-agent delivery workflow |
| `04_sql_data_analyst_agent` | Read-only SQL agents and analysis guardrails | Analyst agent over an in-memory database |
| `05_workflow_automation_agent` | Workflow triage, PII masking, routing | Automation agent for operational requests |

## Quickstart

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -e ".[dev]"
pytest
python -m agentic_ai_masterclass.cli --project all --output-root artifacts
```

Linux or macOS:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
pytest
python -m agentic_ai_masterclass.cli --project all --output-root artifacts
```

Each project writes:

- `answer.md`: the final response or plan
- `trace.json`: step-by-step agent decisions and tool calls
- `scorecard.json`: deterministic quality checks

## Repository Map

```text
.
|-- docs/
|   |-- agentic_ai_cheat_sheet.md
|   |-- agentops_playbook.md
|   |-- best_practices.md
|   |-- evaluation_playbook.md
|   `-- safety_guardrails.md
|-- projects/
|   |-- 01_tool_using_research_agent/
|   |-- 02_rag_support_agent/
|   |-- 03_multi_agent_planner_executor/
|   |-- 04_sql_data_analyst_agent/
|   `-- 05_workflow_automation_agent/
|-- src/agentic_ai_masterclass/
|   |-- agents.py
|   |-- guardrails.py
|   |-- rag.py
|   |-- tools.py
|   `-- projects.py
`-- tests/
```

## Masterclass Mental Model

An agent is not just an LLM prompt. A production-grade agent is a controlled
system that repeatedly observes, reasons, acts through tools, records state,
checks safety constraints, and evaluates whether the result is good enough.

The core loop is:

1. Define the task and success criteria.
2. Validate the input.
3. Plan the next action.
4. Select an approved tool or retrieval source.
5. Execute with timeouts and structured inputs.
6. Store the trace and relevant memory.
7. Evaluate the output against deterministic and human-review criteria.
8. Escalate, retry, or ship with monitoring.

## Production Best Practices

- Keep tools typed, allowlisted, idempotent where possible, and timeout bounded.
- Treat retrieval as a product feature: curated sources, freshness checks,
  citation display, and retrieval quality metrics.
- Log traces, not secrets. Redact emails, phone numbers, tokens, and customer
  identifiers before storing artifacts.
- Separate planner, executor, and reviewer roles when the task has real risk.
- Prefer narrow tools over broad shells or unrestricted browser actions.
- Use offline golden tasks, adversarial prompts, and regression tests before
  adding hosted LLM calls.
- Ship agents with rollback plans, human escalation, and monitoring for drift.

## How To Extend

Replace `DeterministicLLM` in `src/agentic_ai_masterclass/llm.py` with your
provider of choice, then keep the rest of the architecture stable:

- `agents.py`: orchestration patterns
- `tools.py`: tool interface and safe utility tools
- `rag.py`: retrieval and source-grounded answering
- `guardrails.py`: input, tool, SQL, and privacy checks
- `evaluator.py`: deterministic scorecards
- `projects.py`: runnable end-to-end project flows

The discipline is the same whether the model is local, hosted, small, or large:
make the system observable, testable, bounded, and easy to debug.
