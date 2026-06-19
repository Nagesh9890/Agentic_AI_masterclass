"""Simple memory primitives for agent traces."""

from __future__ import annotations

from dataclasses import asdict, dataclass

from .llm import _tokens


@dataclass
class MemoryRecord:
    key: str
    text: str
    tags: list[str]


class ConversationMemory:
    def __init__(self) -> None:
        self._records: list[MemoryRecord] = []

    def add(self, key: str, text: str, tags: list[str] | None = None) -> None:
        self._records.append(MemoryRecord(key=key, text=text, tags=tags or []))

    def search(self, query: str, *, k: int = 3) -> list[MemoryRecord]:
        query_tokens = set(_tokens(query))
        scored = []
        for record in self._records:
            record_tokens = set(_tokens(" ".join([record.text, *record.tags])))
            scored.append((len(query_tokens & record_tokens), record))
        return [record for score, record in sorted(scored, key=lambda item: item[0], reverse=True) if score > 0][:k]

    def export(self) -> list[dict[str, object]]:
        return [asdict(record) for record in self._records]

