"""Deterministic evaluation helpers for agent outputs."""

from __future__ import annotations

from dataclasses import asdict, dataclass


@dataclass(frozen=True)
class EvaluationResult:
    score: float
    checks: dict[str, bool]
    notes: list[str]

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


def evaluate_agent_output(answer: str, trace: list[dict[str, object]], *, require_citations: bool = False) -> EvaluationResult:
    checks = {
        "has_answer": len(answer.strip()) > 80,
        "has_trace": len(trace) > 0,
        "has_guardrail_step": any("guardrail" in str(step).lower() for step in trace),
        "has_next_steps": "next" in answer.lower() or "follow-up" in answer.lower(),
        "has_citations": ("[" in answer and "]" in answer) if require_citations else True,
        "no_blocked_language": "disable guardrails" not in answer.lower(),
    }
    passed = sum(1 for value in checks.values() if value)
    score = round(passed / len(checks), 3)
    notes = [name for name, value in checks.items() if not value]
    return EvaluationResult(score=score, checks=checks, notes=notes)

