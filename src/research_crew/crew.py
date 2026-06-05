from __future__ import annotations

from textwrap import dedent

from crewai import Agent, Crew, LLM, Process, Task

from .config import ResearchCrewSettings, load_settings


def _build_llm(settings: ResearchCrewSettings) -> LLM:
    return LLM(
        model=settings.crewai_model,
        api_key=settings.nebius_api_key,
        base_url=settings.nebius_api_base,
        temperature=settings.temperature,
        max_tokens=settings.max_tokens,
    )


def build_crew(topic: str, settings: ResearchCrewSettings | None = None) -> Crew:
    settings = settings or load_settings()
    llm = _build_llm(settings)

    researcher = Agent(
        role="Breakthrough Technology Researcher",
        goal=(
            "Discover important emerging technologies, identify credible signals, "
            "and explain why they may matter."
        ),
        backstory=(
            "You are a sharp technology scout who studies AI, robotics, climate tech, "
            "quantum computing, biotech, developer tools, and frontier research. You "
            "prefer useful evidence, practical adoption clues, and clear tradeoffs over hype."
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )

    analyst = Agent(
        role="Technology Strategy Analyst",
        goal=(
            "Turn research notes into a clear, structured brief that helps founders, "
            "builders, and investors understand what to do next."
        ),
        backstory=(
            "You combine technical literacy with business judgment. You write concise "
            "reports that include opportunity, readiness, risk, timing, and next-step analysis."
        ),
        llm=llm,
        verbose=True,
        allow_delegation=False,
    )

    research_task = Task(
        description=dedent(
            f"""
            Research the topic: {topic}

            Identify 5 to 7 high-potential technologies, methods, or product directions.
            For each one, capture:
            - what it is
            - why it is emerging now
            - technical or market signals that make it worth watching
            - likely applications
            - major uncertainty or risk
            """
        ).strip(),
        expected_output=(
            "A structured research brief with 5 to 7 promising technologies and concise "
            "evidence-based notes for each."
        ),
        agent=researcher,
    )

    analysis_task = Task(
        description=dedent(
            f"""
            Use the research brief to produce a polished Markdown report about: {topic}

            The report must include:
            - an executive summary
            - ranked technology opportunities
            - adoption timeline
            - risks and constraints
            - recommendations for builders or organizations
            - a short conclusion
            """
        ).strip(),
        expected_output=(
            "A detailed Markdown report with headings, ranked insights, practical "
            "recommendations, and a clear conclusion."
        ),
        agent=analyst,
        context=[research_task],
    )

    return Crew(
        agents=[researcher, analyst],
        tasks=[research_task, analysis_task],
        process=Process.sequential,
        verbose=True,
    )


def run_crew(topic: str) -> str:
    crew = build_crew(topic)
    result = crew.kickoff(inputs={"topic": topic})
    return str(result)
