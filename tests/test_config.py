import os

import pytest

from research_crew.config import DEFAULT_MODEL_ID, MissingConfigurationError, load_settings


def test_missing_api_key_raises(monkeypatch):
    monkeypatch.setenv("NEBIUS_API_KEY", "")

    with pytest.raises(MissingConfigurationError):
        load_settings()


def test_default_model_uses_nebius_model_id(monkeypatch):
    monkeypatch.setenv("NEBIUS_API_KEY", "test-key")
    monkeypatch.delenv("NEBIUS_MODEL_ID", raising=False)
    monkeypatch.delenv("CREWAI_MODEL", raising=False)

    settings = load_settings()

    assert settings.nebius_model_id == DEFAULT_MODEL_ID
    assert settings.crewai_model == f"openai/{DEFAULT_MODEL_ID}"
