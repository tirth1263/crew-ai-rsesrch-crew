from __future__ import annotations

import argparse
from pathlib import Path

from .config import MissingConfigurationError


DEFAULT_TOPIC = "groundbreaking emerging technologies that could shape the next decade"


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run a CrewAI research crew powered by Nebius AI.",
    )
    parser.add_argument(
        "--topic",
        default=DEFAULT_TOPIC,
        help="Research topic for the crew to investigate.",
    )
    parser.add_argument(
        "--save",
        type=Path,
        help="Optional path for saving the final Markdown report.",
    )
    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    try:
        from .crew import run_crew

        result = run_crew(args.topic)
    except ModuleNotFoundError as exc:
        if exc.name == "crewai":
            parser.exit(2, "Missing dependencies. Run `pip install -r requirements.txt` first.\n")
        raise
    except MissingConfigurationError as exc:
        parser.exit(2, f"{exc}\n")

    print("\n=== Research Crew Report ===\n")
    print(result)

    if args.save:
        args.save.parent.mkdir(parents=True, exist_ok=True)
        args.save.write_text(str(result), encoding="utf-8")
        print(f"\nSaved report to: {args.save}")
