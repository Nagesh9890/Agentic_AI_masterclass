"""Deterministic local language-model substitute for offline demos."""

from __future__ import annotations

import re
from collections import Counter


class DeterministicLLM:
    """A small deterministic text synthesizer used in place of hosted LLM APIs.

    The goal is not to mimic an LLM perfectly. It gives the projects a stable
    interface for planning, summarization, and answer synthesis so tests and CI
    can run without network access or API keys.
    """

    def summarize(self, text: str, *, max_sentences: int = 3) -> str:
        sentences = _sentences(text)
        if not sentences:
            return ""
        ranked = sorted(sentences, key=lambda s: (_information_score(s), -sentences.index(s)), reverse=True)
        selected = sorted(ranked[:max_sentences], key=sentences.index)
        return " ".join(selected)

    def synthesize(self, task: str, evidence: list[str], *, sections: list[str] | None = None) -> str:
        sections = sections or ["Answer", "Plan", "Risks", "Next steps"]
        evidence_text = "\n".join(f"- {item}" for item in evidence if item.strip())
        summary = self.summarize(" ".join(evidence), max_sentences=3)
        blocks = [
            f"# {sections[0]}\n\n{summary or task}",
            f"## {sections[1]}\n\n{evidence_text}",
            f"## {sections[2]}\n\nValidate tool outputs, watch for prompt injection, and log every decision.",
            f"## {sections[3]}\n\nAdd regression tests, run an evaluation set, and ship behind monitoring.",
        ]
        return "\n\n".join(blocks)

    def classify(self, text: str, labels: list[str]) -> str:
        tokens = set(_tokens(text))
        best_label = labels[0]
        best_score = -1
        for label in labels:
            label_tokens = set(_tokens(label.replace("_", " ")))
            score = len(tokens & label_tokens)
            if score > best_score:
                best_label = label
                best_score = score
        return best_label


def _sentences(text: str) -> list[str]:
    pieces = re.split(r"(?<=[.!?])\s+", text.strip())
    return [piece.strip() for piece in pieces if piece.strip()]


def _tokens(text: str) -> list[str]:
    return re.findall(r"[a-zA-Z][a-zA-Z0-9_]+", text.lower())


def _information_score(sentence: str) -> int:
    counts = Counter(_tokens(sentence))
    bonus_words = {"agent", "tool", "guardrail", "evaluation", "memory", "rag", "workflow", "trace"}
    return sum(counts.values()) + sum(3 for token in counts if token in bonus_words)

