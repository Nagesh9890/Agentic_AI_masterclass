"""Runnable project implementations for the Agentic AI Masterclass."""

from __future__ import annotations

import json
import sqlite3
from dataclasses import dataclass
from pathlib import Path

from .agents import ExecutorAgent, PlannerAgent, ReviewerAgent, ToolUsingAgent
from .evaluator import evaluate_agent_output
from .guardrails import Guardrails
from .llm import DeterministicLLM
from .rag import SimpleVectorStore, answer_with_sources, support_knowledge_base
from .tools import ToolRegistry, calculator, format_table, make_search_tool


@dataclass(frozen=True)
class ProjectResult:
    project_id: str
    answer_path: Path
    trace_path: Path
    scorecard_path: Path
    score: float


def run_tool_using_research_agent(output_root: Path) -> ProjectResult:
    project_id = "01_tool_using_research_agent"
    llm = DeterministicLLM()
    corpus = {
        "agent-architecture": "A production agent needs a planner, tool contracts, memory policy, guardrails, and evaluation before launch.",
        "tool-ops": "Tools should be allowlisted, typed, timeout bounded, observable, and tested with realistic failure modes.",
        "eval-design": "Agent evaluations should combine golden tasks, adversarial tasks, trace checks, and human review rubrics.",
    }
    tools = ToolRegistry()
    tools.register("search", make_search_tool(corpus))
    tools.register("calculator", calculator)
    guardrails = Guardrails(allowed_tools=tools.names)
    agent = ToolUsingAgent(llm=llm, tools=tools, guardrails=guardrails)
    task = "Create a deployment-ready plan for an agent that uses tools, memory, and evaluations."
    answer = agent.run(task)
    trace = agent.trace()
    scorecard = evaluate_agent_output(answer, trace)
    return _write_artifacts(output_root, project_id, answer, trace, scorecard.to_dict())


def run_rag_support_agent(output_root: Path) -> ProjectResult:
    project_id = "02_rag_support_agent"
    llm = DeterministicLLM()
    guardrails = Guardrails()
    question = "Why did my invoice validation workflow fail and how should support fix it?"
    decision = guardrails.validate_user_input(question)
    store = SimpleVectorStore(support_knowledge_base())
    answer, citations = answer_with_sources(question, store, llm)
    answer += "\n\n## Citations\n\n" + "\n".join(f"- [{item['doc_id']}] {item['title']}" for item in citations)
    trace = [
        {"name": "input_guardrail", "detail": decision.reason, "metadata": {"allowed": decision.allowed}},
        {"name": "retrieve", "detail": "Retrieved support knowledge base documents", "metadata": {"citations": citations}},
        {"name": "synthesize", "detail": "Generated answer grounded in retrieved evidence", "metadata": {}},
    ]
    scorecard = evaluate_agent_output(answer, trace, require_citations=True)
    return _write_artifacts(output_root, project_id, answer, trace, scorecard.to_dict())


def run_multi_agent_planner_executor(output_root: Path) -> ProjectResult:
    project_id = "03_multi_agent_planner_executor"
    goal = "Launch an internal agent that summarizes customer escalations and proposes next actions."
    guardrails = Guardrails()
    decision = guardrails.validate_user_input(goal)
    planner = PlannerAgent()
    executor = ExecutorAgent()
    reviewer = ReviewerAgent()
    plan = planner.plan(goal)
    outputs = executor.execute(plan)
    review = reviewer.review(outputs)
    answer = "\n".join(
        [
            "# Multi-Agent Delivery Plan",
            "",
            "## Plan",
            *[f"- {item}" for item in plan],
            "",
            "## Execution",
            *[f"- {item}" for item in outputs],
            "",
            "## Review",
            f"- Approved: {review['approved']}",
            *[f"- Risk: {risk}" for risk in review["risks"]],
            "",
            "## Next steps",
            "- Add role-specific prompts, shared state schema, and task-level evaluation gates.",
        ]
    )
    trace = [
        {"name": "input_guardrail", "detail": decision.reason, "metadata": {"allowed": decision.allowed}},
        {"name": "planner", "detail": "Created staged plan", "metadata": {"plan": plan}},
        {"name": "executor", "detail": "Executed staged plan", "metadata": {"outputs": outputs}},
        {"name": "reviewer", "detail": "Reviewed execution artifacts", "metadata": review},
    ]
    scorecard = evaluate_agent_output(answer, trace)
    return _write_artifacts(output_root, project_id, answer, trace, scorecard.to_dict())


def run_sql_data_analyst_agent(output_root: Path) -> ProjectResult:
    project_id = "04_sql_data_analyst_agent"
    guardrails = Guardrails()
    question = "Which product line has the highest refund rate and where should operations focus next?"
    sql = """
    SELECT product_line,
           COUNT(*) AS orders,
           SUM(refunded) AS refunds,
           ROUND(1.0 * SUM(refunded) / COUNT(*), 3) AS refund_rate
    FROM orders
    GROUP BY product_line
    ORDER BY refund_rate DESC
    """
    input_decision = guardrails.validate_user_input(question)
    sql_decision = guardrails.validate_read_only_sql(sql)
    rows = _query_demo_orders(sql)
    table = format_table(["product_line", "orders", "refunds", "refund_rate"], rows)
    answer = "\n".join(
        [
            "# SQL Data Analyst Agent",
            "",
            "The highest refund rate belongs to the first row returned by the read-only analysis query.",
            "",
            table,
            "",
            "## Next steps",
            "- Investigate onboarding, fulfillment notes, and support transcripts for the top refunding product line.",
            "- Add a saved metric and alert when refund rate moves above the baseline.",
        ]
    )
    trace = [
        {"name": "input_guardrail", "detail": input_decision.reason, "metadata": {"allowed": input_decision.allowed}},
        {"name": "sql_guardrail", "detail": sql_decision.reason, "metadata": {"allowed": sql_decision.allowed, "sql": sql}},
        {"name": "execute_sql", "detail": "Ran read-only aggregate query", "metadata": {"rows": rows}},
    ]
    scorecard = evaluate_agent_output(answer, trace)
    return _write_artifacts(output_root, project_id, answer, trace, scorecard.to_dict())


def run_workflow_automation_agent(output_root: Path) -> ProjectResult:
    project_id = "05_workflow_automation_agent"
    guardrails = Guardrails()
    requests = [
        "Finance P1: invoice validation failed for customer jane@example.com and renewal is blocked.",
        "IT request: please provision analytics dashboard access for the regional lead.",
        "Customer success: schedule a follow-up because phone +1 415 555 0199 reported repeated sync failures.",
    ]
    labels = ["finance_priority", "access_request", "customer_follow_up"]
    trace: list[dict[str, object]] = []
    actions = []
    llm = DeterministicLLM()
    for raw_request in requests:
        masked = guardrails.mask_sensitive_text(raw_request)
        decision = guardrails.validate_user_input(masked)
        label = llm.classify(masked, labels)
        action = _action_for_label(label)
        actions.append((label, masked, action))
        trace.append(
            {
                "name": "triage_guardrail",
                "detail": decision.reason,
                "metadata": {"allowed": decision.allowed, "label": label, "masked": masked},
            }
        )
    answer = "\n".join(
        [
            "# Workflow Automation Agent",
            "",
            "## Routed work",
            *[f"- {label}: {masked} -> {action}" for label, masked, action in actions],
            "",
            "## Next steps",
            "- Connect each route to an approval queue before automating external side effects.",
            "- Track precision, false positives, manual overrides, and time saved per workflow.",
        ]
    )
    scorecard = evaluate_agent_output(answer, trace)
    return _write_artifacts(output_root, project_id, answer, trace, scorecard.to_dict())


PROJECT_REGISTRY = {
    "01_tool_using_research_agent": run_tool_using_research_agent,
    "02_rag_support_agent": run_rag_support_agent,
    "03_multi_agent_planner_executor": run_multi_agent_planner_executor,
    "04_sql_data_analyst_agent": run_sql_data_analyst_agent,
    "05_workflow_automation_agent": run_workflow_automation_agent,
}


def run_project(project: str, output_root: Path) -> list[ProjectResult]:
    output_root.mkdir(parents=True, exist_ok=True)
    if project == "all":
        return [runner(output_root) for runner in PROJECT_REGISTRY.values()]
    if project not in PROJECT_REGISTRY:
        known = ", ".join(["all", *PROJECT_REGISTRY])
        raise KeyError(f"Unknown project '{project}'. Choose one of: {known}")
    return [PROJECT_REGISTRY[project](output_root)]


def _write_artifacts(
    output_root: Path,
    project_id: str,
    answer: str,
    trace: list[dict[str, object]],
    scorecard: dict[str, object],
) -> ProjectResult:
    project_dir = output_root / project_id
    project_dir.mkdir(parents=True, exist_ok=True)
    answer_path = project_dir / "answer.md"
    trace_path = project_dir / "trace.json"
    scorecard_path = project_dir / "scorecard.json"
    answer_path.write_text(answer + "\n", encoding="utf-8")
    trace_path.write_text(json.dumps(trace, indent=2), encoding="utf-8")
    scorecard_path.write_text(json.dumps(scorecard, indent=2), encoding="utf-8")
    return ProjectResult(project_id, answer_path, trace_path, scorecard_path, float(scorecard["score"]))


def _query_demo_orders(sql: str) -> list[tuple[object, ...]]:
    connection = sqlite3.connect(":memory:")
    connection.execute("CREATE TABLE orders (order_id INTEGER, product_line TEXT, refunded INTEGER)")
    connection.executemany(
        "INSERT INTO orders VALUES (?, ?, ?)",
        [
            (1, "automation", 0),
            (2, "automation", 1),
            (3, "automation", 1),
            (4, "analytics", 0),
            (5, "analytics", 0),
            (6, "analytics", 1),
            (7, "support", 0),
            (8, "support", 0),
            (9, "support", 0),
        ],
    )
    rows = connection.execute(sql).fetchall()
    connection.close()
    return rows


def _action_for_label(label: str) -> str:
    return {
        "finance_priority": "open finance incident, assign owner, send customer update",
        "access_request": "check entitlement, request manager approval, provision least privilege",
        "customer_follow_up": "create success task, attach sync diagnostics, schedule follow-up",
    }[label]

