from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml


def load_config(config_path: str | Path | None = None) -> dict[str, Any]:
    path = Path(config_path or Path(__file__).with_name("config.yaml"))
    with path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle) or {}


def get_app_info(config_path: str | Path | None = None) -> dict[str, Any]:
    config = load_config(config_path)
    return {
        "project_name": "NyayaSaathi",
        "llm_provider": config.get("llm", {}).get("provider", ""),
        "vector_index": config.get("pinecone", {}).get("index_name", ""),
    }
