from __future__ import annotations

from pydantic import Field
from pydantic_settings import BaseSettings

ATLAS_CLOUD_BASE_URL = "https://api.atlascloud.ai/v1"
ATLAS_CLOUD_DEFAULT_MODEL = "qwen/qwen3.5-flash"


class Settings(BaseSettings):
    model_config = {"env_prefix": "ANIMA_", "env_file": ".env", "extra": "ignore"}

    # LLM
    llm_api_key: str = ""
    llm_model: str = "gpt-4o"
    llm_base_url: str | None = None
    llm_disable_thinking: bool = False
    atlascloud_api_key: str = Field(default="", validation_alias="ATLASCLOUD_API_KEY")
    atlascloud_model: str = Field(default=ATLAS_CLOUD_DEFAULT_MODEL, validation_alias="ATLASCLOUD_MODEL")
    atlascloud_api_base: str = Field(default=ATLAS_CLOUD_BASE_URL, validation_alias="ATLASCLOUD_API_BASE")

    # API server
    api_host: str = "0.0.0.0"
    api_port: int = 8080

    # MQTT
    mqtt_host: str = "localhost"
    mqtt_port: int = 1883

    # Xiaomi Cloud (optional, for token acquisition)
    xiaomi_cloud_user: str = ""
    xiaomi_cloud_pass: str = ""

    # Paths
    data_dir: str = "data"
    skills_dir: str = "skills"
    audio_library_dir: str = ""


settings = Settings()
