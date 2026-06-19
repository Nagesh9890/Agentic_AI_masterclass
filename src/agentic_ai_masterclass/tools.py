"""Tool interfaces used by the project agents."""

from __future__ import annotations

import ast
import operator
from dataclasses import dataclass
from typing import Callable, Iterable

from .llm import _tokens


@dataclass(frozen=True)
class ToolResult:
    name: str
    input: str
    output: str
    metadata: dict[str, object]


class ToolRegistry:
    def __init__(self) -> None:
        self._tools: dict[str, Callable[[str], ToolResult]] = {}

    def register(self, name: str, fn: Callable[[str], ToolResult]) -> None:
        self._tools[name] = fn

    def run(self, name: str, tool_input: str) -> ToolResult:
        if name not in self._tools:
            raise KeyError(f"Unknown tool: {name}")
        return self._tools[name](tool_input)

    @property
    def names(self) -> set[str]:
        return set(self._tools)


def calculator(expression: str) -> ToolResult:
    value = _safe_eval(expression)
    return ToolResult("calculator", expression, str(value), {"type": "math"})


def make_search_tool(corpus: dict[str, str]) -> Callable[[str], ToolResult]:
    def search(query: str) -> ToolResult:
        query_tokens = set(_tokens(query))
        scored: list[tuple[int, str, str]] = []
        for doc_id, text in corpus.items():
            score = len(query_tokens & set(_tokens(text)))
            scored.append((score, doc_id, text))
        results = [
            {"id": doc_id, "score": score, "snippet": text[:220]}
            for score, doc_id, text in sorted(scored, reverse=True)
            if score > 0
        ][:3]
        output = "\n".join(f"[{item['id']}] {item['snippet']}" for item in results)
        return ToolResult("search", query, output or "No relevant documents found.", {"results": results})

    return search


def format_table(headers: Iterable[str], rows: Iterable[Iterable[object]]) -> str:
    headers = list(headers)
    rows = [list(row) for row in rows]
    widths = [len(str(header)) for header in headers]
    for row in rows:
        for idx, cell in enumerate(row):
            widths[idx] = max(widths[idx], len(str(cell)))
    header_line = "| " + " | ".join(str(h).ljust(widths[i]) for i, h in enumerate(headers)) + " |"
    separator = "| " + " | ".join("-" * widths[i] for i in range(len(headers))) + " |"
    body = ["| " + " | ".join(str(c).ljust(widths[i]) for i, c in enumerate(row)) + " |" for row in rows]
    return "\n".join([header_line, separator, *body])


ALLOWED_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
}


def _safe_eval(expression: str) -> float:
    node = ast.parse(expression, mode="eval")
    return float(_eval_node(node.body))


def _eval_node(node: ast.AST) -> float:
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return float(node.value)
    if isinstance(node, ast.UnaryOp) and type(node.op) in ALLOWED_OPERATORS:
        return ALLOWED_OPERATORS[type(node.op)](_eval_node(node.operand))
    if isinstance(node, ast.BinOp) and type(node.op) in ALLOWED_OPERATORS:
        return ALLOWED_OPERATORS[type(node.op)](_eval_node(node.left), _eval_node(node.right))
    raise ValueError("Expression contains unsupported syntax")

