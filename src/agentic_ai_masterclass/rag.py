"""Lightweight retrieval-augmented generation components."""

from __future__ import annotations

from dataclasses import dataclass

from .llm import DeterministicLLM, _tokens


@dataclass(frozen=True)
class Document:
    doc_id: str
    title: str
    text: str
    metadata: dict[str, str]


class SimpleVectorStore:
    def __init__(self, documents: list[Document]) -> None:
        self.documents = documents

    def retrieve(self, query: str, *, k: int = 3) -> list[tuple[Document, int]]:
        query_tokens = set(_tokens(query))
        scored: list[tuple[int, Document]] = []
        for document in self.documents:
            doc_tokens = set(_tokens(f"{document.title} {document.text}"))
            score = len(query_tokens & doc_tokens)
            scored.append((score, document))
        return [(document, score) for score, document in sorted(scored, key=lambda item: item[0], reverse=True) if score > 0][:k]


def answer_with_sources(query: str, store: SimpleVectorStore, llm: DeterministicLLM) -> tuple[str, list[dict[str, object]]]:
    retrieved = store.retrieve(query, k=3)
    evidence = [f"[{doc.doc_id}] {doc.title}: {doc.text}" for doc, _score in retrieved]
    answer = llm.synthesize(query, evidence, sections=["Resolution", "Evidence", "Risks", "Follow-up"])
    citations = [{"doc_id": doc.doc_id, "title": doc.title, "score": score} for doc, score in retrieved]
    return answer, citations


def support_knowledge_base() -> list[Document]:
    return [
        Document(
            "billing-policy",
            "Invoice validation policy",
            "Invoices fail validation when purchase order id, vendor tax id, or approval status is missing.",
            {"domain": "billing"},
        ),
        Document(
            "workflow-runbook",
            "Workflow retry runbook",
            "A failed validation workflow should be retried only after fixing the source record and confirming idempotency.",
            {"domain": "operations"},
        ),
        Document(
            "security-note",
            "Support security note",
            "Support agents must redact emails and phone numbers before storing traces or forwarding messages.",
            {"domain": "security"},
        ),
        Document(
            "sla-policy",
            "Customer SLA policy",
            "Priority one finance tickets require an owner, impact note, and customer-facing update within one hour.",
            {"domain": "support"},
        ),
    ]

