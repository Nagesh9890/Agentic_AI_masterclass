# Project 03: Multi-Agent Planner Executor

This project separates a complex workflow into three roles:

- planner
- executor
- reviewer

The purpose is not to create more agents for decoration. The purpose is to make
responsibilities explicit so the system is easier to evaluate and debug.

## What You Learn

- How to split planning, execution, and review
- How to pass structured state between roles
- How to inspect risk before final delivery

## Run It

```powershell
python -m agentic_ai_masterclass.cli --project 03_multi_agent_planner_executor --output-root artifacts
```

## Production Upgrade Path

- Give each role a separate prompt and evaluation rubric.
- Add role-specific permissions.
- Store intermediate artifacts.
- Add reviewer veto logic for risky plans.

