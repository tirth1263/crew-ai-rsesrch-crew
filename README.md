# CrewAI Research Crew

An AI research crew built with CrewAI and Nebius AI. The project coordinates specialized agents that discover, evaluate, and summarize emerging technology trends using Meta-Llama-3.1-70B-Instruct as the default reasoning model.

Live website: https://tirth1263.github.io/crew-ai-rsesrch-crew/

Repository: https://github.com/tirth1263/crew-ai-rsesrch-crew

## Why this project is useful

Technology research is noisy. New frameworks, model releases, robotics systems, quantum tooling, climate hardware, and human-AI workflows appear constantly, but teams still need a clear way to separate signal from hype. This starter crew turns a broad research topic into a structured Markdown brief with trend context, commercial potential, technical readiness, risks, and recommended next steps.

The project is intentionally small enough to understand quickly, but organized so it can grow into a more advanced research assistant. Add search tools, extra agents, custom scoring rubrics, report exporters, or scheduled runs as your workflow matures.

## Features

- Specialized research agent for discovering relevant breakthrough technologies.
- Strategy analyst agent for turning raw findings into an executive-ready brief.
- Nebius AI integration through an OpenAI-compatible API base URL.
- Default Meta-Llama-3.1-70B-Instruct model configuration.
- Sequential CrewAI process for predictable task execution.
- Clean CLI entry point with custom research topics.
- Markdown output that can be copied into reports, docs, or dashboards.
- Deployment-ready GitHub Pages website in the `docs/` directory.

## Tech stack

- Python 3.10 to 3.13
- CrewAI
- LiteLLM provider support through `crewai[litellm]`
- Nebius AI Token Factory API
- python-dotenv
- Static HTML, CSS, and JavaScript for the project website

## Installation

1. Clone the repository:

```bash
git clone https://github.com/tirth1263/crew-ai-rsesrch-crew.git
cd crew-ai-rsesrch-crew
```

2. Install dependencies:

```bash
# Using pip
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

On Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Or using uv:

```bash
uv sync
```

3. Create a `.env` file in the project root and add your Nebius API key:

```env
NEBIUS_API_KEY=your_api_key_here
```

You can get a key from the Nebius Token Factory: https://studio.nebius.ai/

## Usage

Run the research crew with the default topic:

```bash
python main.py
```

Run it with your own research topic:

```bash
python main.py --topic "breakthroughs in sustainable robotics"
```

Save the report to a Markdown file:

```bash
python main.py --topic "the next big trend in AI agents" --save reports/ai-agents.md
```

## Example tasks

- Identify the next big trend in AI.
- Analyze emerging technologies in quantum computing.
- Research breakthroughs in sustainable tech.
- Investigate the future of human-AI collaboration.
- Explore cutting-edge developments in robotics.

## How it works

The crew uses two agents:

1. Breakthrough Technology Researcher
   - Finds promising emerging technologies.
   - Separates credible signals from hype.
   - Captures technical, market, and adoption context.

2. Technology Strategy Analyst
   - Converts research notes into a polished Markdown report.
   - Highlights opportunities, risks, timing, and recommended next steps.
   - Produces a structured brief that is easy for readers to scan.

The tasks run sequentially. First, the researcher gathers and organizes the discovery brief. Then, the analyst uses that context to create the final report.

## Environment variables

| Variable | Required | Default | Description |
| --- | --- | --- | --- |
| `NEBIUS_API_KEY` | Yes | None | Your Nebius API key. |
| `NEBIUS_MODEL_ID` | No | `meta-llama/Meta-Llama-3.1-70B-Instruct` | Model ID sent to Nebius. |
| `NEBIUS_API_BASE` | No | `https://api.tokenfactory.nebius.com/v1/` | OpenAI-compatible Nebius endpoint. |
| `CREWAI_MODEL` | No | `openai/meta-llama/Meta-Llama-3.1-70B-Instruct` | CrewAI/LiteLLM model string. |
| `CREW_TEMPERATURE` | No | `0.25` | Creativity level for the agents. |
| `CREW_MAX_TOKENS` | No | `4000` | Maximum tokens for model responses. |

## Project structure

```text
.
├── docs/                  # Published GitHub Pages website
├── src/research_crew/     # CrewAI application code
├── tests/                 # Lightweight configuration tests
├── .env.example           # Safe environment template
├── main.py                # CLI entry point shown in the quickstart
├── pyproject.toml         # uv/project metadata
├── requirements.txt       # pip dependencies
└── README.md
```

## Customization ideas

- Add a web search tool for live source-backed research.
- Add a market analyst, technical reviewer, or risk analyst agent.
- Save final reports as HTML, PDF, or DOCX.
- Schedule recurring trend scans.
- Build a Streamlit, FastAPI, or Next.js dashboard around the crew.

## Notes

This starter does not commit your `.env` file or API key. Keep secrets local and rotate them if they are ever exposed.
