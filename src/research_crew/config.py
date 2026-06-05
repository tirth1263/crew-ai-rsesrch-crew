from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv


DEFAULT_MODEL_ID = "meta-llama/Meta-Llama-3.1-70B-Instruct"
DEFAULT_API_BASE = "https://api.tokenfactory.nebius.com/v1/"


class MissingConfigurationError(RuntimeError):
    """Raised when the local environment is missing required settings."""


@dataclass(frozen=True)
class ResearchCrewSettings:
    nebius_api_key: str
    nebius_model_id: str = DEFAULT_MODEL_ID
    nebius_api_base: str = DEFAULT_API_BASE
    crewai_model: str = f"openai/{DEFAULT_MODEL_ID}"
    temperature: float = 0.25
    max_tokens: int = 4000


def _float_from_env(name: str, default: float) -> float:
    value = os.getenv(name)
    if value is None or value.strip() == "":
        return default
    return float(value)


def _int_from_env(name: str, default: int) -> int:
    value = os.getenv(name)
    if value is None or value.strip() == "":
        return default
    return int(value)


def load_settings() -> ResearchCrewSettings:
    load_dotenv()

    api_key = os.getenv("NEBIUS_API_KEY", "").strip()
    if not api_key:
        raise MissingConfigurationError(
            "Missing NEBIUS_API_KEY. Create a .env file from .env.example and add your Nebius key."
        )

    model_id = os.getenv("NEBIUS_MODEL_ID", DEFAULT_MODEL_ID).strip()
    crewai_model = os.getenv("CREWAI_MODEL", f"openai/{model_id}").strip()

    return ResearchCrewSettings(
        nebius_api_key=api_key,
        nebius_model_id=model_id,
        nebius_api_base=os.getenv("NEBIUS_API_BASE", DEFAULT_API_BASE).strip(),
        crewai_model=crewai_model,
        temperature=_float_from_env("CREW_TEMPERATURE", 0.25),
        max_tokens=_int_from_env("CREW_MAX_TOKENS", 4000),
    )
