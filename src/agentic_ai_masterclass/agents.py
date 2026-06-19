"""Reusable agent patterns used by the masterclass projects."""

from __future__ import annotations

from dataclasses import dataclass, field

from .guardrails import Guardrails
from .llm import DeterministicLLM
from .memory import ConversationMemory
from .tools import ToolRegistry


@dataclass
class AgentStep:
    name: str
    detail: str
    metadata: dict[str, object] = field(default_factory=dict)

    def to_dict(self) -> dict[str, object]:
        return {"name": self.name, "detail": self.detail, "metadata": self.metadata}


class ToolUsingAgent:
    def __init__(self, *, llm: DeterministicLLM, tools: ToolRegistry, guardrails: Guardrails) -> None:
        self.llm = llm
        self.tools = tools
        self.guardrails = guardrails
        self.memory = ConversationMemory()
        self.steps: list[AgentStep] = []

    def run(self, task: str) -> str:
        decision = self.guardrails.validate_user_input(task)
        self.steps.append(AgentStep("input_guardrail", decision.reason, {"allowed": decision.allowed}))
        if not decision.allowed:
            return f"Request blocked: {decision.reason}"

        search_decision = self.guardrails.validate_tool("search")
        self.steps.append(AgentStep("tool_guardrail", search_decision.reason, {"tool": "search"}))
        search_result = self.tools.run("search", task)
        self.steps.append(AgentStep("tool:search", search_result.output, search_result.metadata))

        calc_decision = self.guardrails.validate_tool("calculator")
        self.steps.append(AgentStep("tool_guardrail", calc_decision.reason, {"tool": "calculator"}))
        estimate = self.tools.run("calculator", "(8 * 3) + 6")
        self.steps.append(AgentStep("tool:calculator", f"Estimated implementation points: {estimate.output}", estimate.metadata))

        evidence = [
            search_result.output,
            f"Implementation estimate: {estimate.output} points",
            "Use bounded loops, typed tool contracts, and trace-level evaluation before deployment.",
        ]
        answer = self.llm.synthesize(task, evidence)
        self.memory.add("final_answer", answer, ["answer", "tool-use"])
        return answer

    def trace(self) -> list[dict[str, object]]:
        return [step.to_dict() for step in self.steps]


class PlannerAgent:
    def plan(self, goal: str) -> list[str]:
        return [
            f"Clarify success criteria for: {goal}",
            "Select tools and define input-output schemas",
            "Execute each step with guardrails and trace logging",
            "Review evidence, risks, and missing assumptions",
        ]


class ExecutorAgent:
    def execute(self, plan: list[str]) -> list[str]:
        return [f"Completed: {item}" for item in plan]


class ReviewerAgent:
    def review(self, outputs: list[str]) -> dict[str, object]:
        risks = ["Confirm tool permissions before production", "Add regression tests for every tool failure path"]
        return {"approved": len(outputs) >= 3, "risks": risks, "output_count": len(outputs)}

