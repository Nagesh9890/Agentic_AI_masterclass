"""Command line runner for the masterclass projects."""

from __future__ import annotations

import argparse
from pathlib import Path

from .projects import PROJECT_REGISTRY, run_project


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Run Agentic AI Masterclass projects.")
    parser.add_argument(
        "--project",
        default="all",
        choices=["all", *PROJECT_REGISTRY.keys()],
        help="Project id to run. Use 'all' to execute every project.",
    )
    parser.add_argument(
        "--output-root",
        default="artifacts",
        help="Directory where answer, trace, and scorecard files are written.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    results = run_project(args.project, Path(args.output_root))
    for result in results:
        print(
            f"{result.project_id}: score={result.score:.3f} "
            f"answer={result.answer_path} trace={result.trace_path} scorecard={result.scorecard_path}"
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

