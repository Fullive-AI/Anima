from __future__ import annotations

import importlib


def _reload_llm_config(monkeypatch, **env: str):
    for key in (
        "ANIMA_LLM_API_KEY",
        "ANIMA_LLM_MODEL",
        "ANIMA_LLM_BASE_URL",
        "ATLASCLOUD_API_KEY",
        "ATLASCLOUD_MODEL",
        "ATLASCLOUD_API_BASE",
    ):
        monkeypatch.delenv(key, raising=False)
    for key, value in env.items():
        monkeypatch.setenv(key, value)

    import core.llm.config as llm_config
    import core.runtime.config as runtime_config

    importlib.reload(runtime_config)
    return importlib.reload(llm_config)


def test_resolve_llm_config_uses_atlascloud_alias_when_anima_key_is_empty(monkeypatch):
    llm_config = _reload_llm_config(monkeypatch, ATLASCLOUD_API_KEY="ak-atlas")

    resolved = llm_config.resolve_llm_config()

    assert resolved.api_key == "ak-atlas"
    assert resolved.base_url == "https://api.atlascloud.ai/v1"
    assert resolved.model == "qwen/qwen3.5-flash"
    assert resolved.source == "atlascloud"


def test_resolve_llm_config_allows_atlascloud_model_and_base_overrides(monkeypatch):
    llm_config = _reload_llm_config(
        monkeypatch,
        ATLASCLOUD_API_KEY="ak-atlas",
        ATLASCLOUD_MODEL="deepseek-ai/deepseek-v4-pro",
        ATLASCLOUD_API_BASE="https://proxy.example/v1",
    )

    resolved = llm_config.resolve_llm_config()

    assert resolved.api_key == "ak-atlas"
    assert resolved.base_url == "https://proxy.example/v1"
    assert resolved.model == "deepseek-ai/deepseek-v4-pro"
    assert resolved.source == "atlascloud"


def test_resolve_llm_config_keeps_anima_llm_env_first(monkeypatch):
    llm_config = _reload_llm_config(
        monkeypatch,
        ANIMA_LLM_API_KEY="sk-anima",
        ANIMA_LLM_MODEL="gpt-4o-mini",
        ANIMA_LLM_BASE_URL="https://openai-compatible.example/v1",
        ATLASCLOUD_API_KEY="ak-atlas",
    )

    resolved = llm_config.resolve_llm_config()

    assert resolved.api_key == "sk-anima"
    assert resolved.base_url == "https://openai-compatible.example/v1"
    assert resolved.model == "gpt-4o-mini"
    assert resolved.source == "env"


def test_resolve_llm_config_keeps_dashboard_credentials_first(monkeypatch):
    llm_config = _reload_llm_config(monkeypatch, ATLASCLOUD_API_KEY="ak-atlas")

    resolved = llm_config.resolve_llm_config(
        {
            "llm_api_key": "sk-dashboard",
            "llm_model": "gpt-4o",
            "llm_base_url": "https://dashboard.example/v1",
        }
    )

    assert resolved.api_key == "sk-dashboard"
    assert resolved.base_url == "https://dashboard.example/v1"
    assert resolved.model == "gpt-4o"
    assert resolved.source == "dashboard"
