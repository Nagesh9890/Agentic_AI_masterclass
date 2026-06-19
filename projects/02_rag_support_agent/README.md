# Project 02: RAG Support Agent

This project builds a support agent that retrieves policy and runbook snippets
before answering. The response includes citations so a user can inspect the
evidence.

## What You Learn

- How retrieval changes the answer contract
- How to keep source metadata
- How to evaluate citations
- How to design support workflows that do not guess

## Run It

```powershell
python -m agentic_ai_masterclass.cli --project 02_rag_support_agent --output-root artifacts
```

## Production Upgrade Path

- Add document ingestion and freshness checks.
- Evaluate retrieval precision and recall separately.
- Enforce access control at retrieval time.
- Add a fallback for insufficient evidence.

