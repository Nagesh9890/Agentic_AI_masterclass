from pathlib import Path

from agentic_ai_masterclass.projects import PROJECT_REGISTRY, run_project


def test_registry_contains_five_projects() -> None:
    assert len(PROJECT_REGISTRY) == 5


def test_single_project_writes_artifacts(tmp_path: Path) -> None:
    results = run_project("01_tool_using_research_agent", tmp_path)
    assert len(results) == 1
    result = results[0]
    assert result.score >= 0.8
    assert result.answer_path.exists()
    assert result.trace_path.exists()
    assert result.scorecard_path.exists()


def test_all_projects_are_runnable(tmp_path: Path) -> None:
    results = run_project("all", tmp_path)
    assert len(results) == 5
    assert all(result.score >= 0.8 for result in results)

