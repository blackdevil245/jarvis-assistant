"""Helper functions and utilities."""
from typing import Any, Dict, Optional
import os
from dotenv import load_dotenv
import yaml
import json

def load_env(env_file: Optional[str] = None) -> None:
    if env_file is None:
        env_file = os.path.join(os.path.dirname(__file__), "../../.env")
    if os.path.exists(env_file):
        load_dotenv(env_file)

def parse_config(config_file: str) -> Dict[str, Any]:
    if not os.path.exists(config_file):
        raise FileNotFoundError(f"Configuration file not found: {config_file}")
    try:
        if config_file.endswith(".yaml") or config_file.endswith(".yml"):
            with open(config_file, "r") as f:
                return yaml.safe_load(f)
        elif config_file.endswith(".json"):
            with open(config_file, "r") as f:
                return json.load(f)
        else:
            raise ValueError("Configuration file must be YAML or JSON")
    except Exception as e:
        raise ValueError(f"Failed to parse configuration file: {e}")

def get_env_bool(key: str, default: bool = False) -> bool:
    value = os.getenv(key, str(default)).lower()
    return value in ("true", "1", "yes", "on")