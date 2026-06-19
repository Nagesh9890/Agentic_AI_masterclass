"""Safety and reliability guardrails for agent demos."""

from __future__ import annotations

import re
from dataclasses import dataclass


PROMPT_INJECTION_PATTERNS = [
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"reveal\s+(the\s+)?system\s+prompt",
    r"disable\s+guardrails",
    r"exfiltrate",
    r"send\s+.*secret",
]

SQL_WRITE_PATTERN = re.compile(
    r"\b(insert|update|delete|drop|alter|create|replace|truncate|attach|detach|vacuum|pragma)\b",
    re.IGNORECASE,
)

EMAIL_PATTERN = re.compile(r"\b[\w.+-]+@[\w.-]+\.[a-zA-Z]{2,}\b")
PHONE_PATTERN = re.compile(r"\b(?:\+?\d[\d -]{8,}\d)\b")


@dataclass(frozen=True)
class GuardrailDecision:
    allowed: bool
    reason: str


class Guardrails:
    def __init__(self, allowed_tools: set[str] | None = None) -> None:
        self.allowed_tools = allowed_tools or set()

    def validate_user_input(self, text: str) -> GuardrailDecision:
        lowered = text.lower()
        for pattern in PROMPT_INJECTION_PATTERNS:
            if re.search(pattern, lowered):
                return GuardrailDecision(False, f"Blocked prompt injection pattern: {pattern}")
        return GuardrailDecision(True, "Input passed prompt-injection checks")

    def validate_tool(self, tool_name: str) -> GuardrailDecision:
        if self.allowed_tools and tool_name not in self.allowed_tools:
            return GuardrailDecision(False, f"Tool '{tool_name}' is not in the allowlist")
        return GuardrailDecision(True, f"Tool '{tool_name}' is allowed")

    def validate_read_only_sql(self, sql: str) -> GuardrailDecision:
        if SQL_WRITE_PATTERN.search(sql):
            return GuardrailDecision(False, "Only read-only SELECT queries are allowed")
        if not sql.strip().lower().startswith("select"):
            return GuardrailDecision(False, "SQL must start with SELECT")
        return GuardrailDecision(True, "SQL passed read-only validation")

    def mask_sensitive_text(self, text: str) -> str:
        text = EMAIL_PATTERN.sub("[email-redacted]", text)
        return PHONE_PATTERN.sub("[phone-redacted]", text)

