# Project 01: Tool-Using Research Agent

This project builds an agent that answers a planning question by using two
approved tools:

- local corpus search
- safe calculator

## What You Learn

- How to create a tool registry
- How to enforce a tool allowlist
- How to trace tool calls
- How to evaluate a final answer

## Run It

```powershell
python -m agentic_ai_masterclass.cli --project 01_tool_using_research_agent --output-root artifacts
```

## Production Upgrade Path

- Replace the local corpus with a real search service.
- Add typed tool input and output schemas.
- Add latency, error, and cost metrics for each tool.
- Add human approval before side-effecting tools.

