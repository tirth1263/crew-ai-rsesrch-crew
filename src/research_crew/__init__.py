"""CrewAI research crew package."""

__all__ = ["run_crew"]


def run_crew(topic: str) -> str:
    from .crew import run_crew as _run_crew

    return _run_crew(topic)
