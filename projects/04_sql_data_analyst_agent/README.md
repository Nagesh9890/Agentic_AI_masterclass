# Project 04: SQL Data Analyst Agent

This project builds a data analyst agent that runs a read-only SQL query against
an in-memory dataset. The SQL guardrail blocks write operations and requires the
query to start with `SELECT`.

## What You Learn

- How to wrap database access in a narrow tool
- How to enforce read-only analysis
- How to turn query results into an answer
- How to preserve SQL in the trace for auditability

## Run It

```powershell
python -m agentic_ai_masterclass.cli --project 04_sql_data_analyst_agent --output-root artifacts
```

## Production Upgrade Path

- Use a read replica or warehouse role.
- Add a semantic layer for approved metrics.
- Limit row counts and query time.
- Require explanation before running expensive queries.

