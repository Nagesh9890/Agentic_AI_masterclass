# Project 05: Workflow Automation Agent

This project triages operational requests into workflow routes while masking
emails and phone numbers before traces are stored.

## What You Learn

- How to route work by intent
- How to redact sensitive text
- How to keep automation human-approved before side effects
- How to monitor false positives and manual overrides

## Run It

```powershell
python -m agentic_ai_masterclass.cli --project 05_workflow_automation_agent --output-root artifacts
```

## Production Upgrade Path

- Connect routes to ticketing or workflow systems.
- Add confidence thresholds and human review queues.
- Track precision, recall, and override rate.
- Require approval before sending external messages.

