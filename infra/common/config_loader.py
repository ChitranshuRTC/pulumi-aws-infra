from pathlib import Path
from typing import Any, Dict

import yaml


def load_config(environment: str = "dev") -> Dict[str, Any]:
    """
    Load environment config file.
    Example:
    infra/config_env/dev/config.yaml
    """

    config_path = (
        Path(__file__).resolve().parent.parent
        / "config_env"
        / environment
        / "config.yaml"
    )

    if not config_path.exists():
        raise FileNotFoundError(
            f"Config file not found: {config_path}"
        )

    with open(config_path, "r", encoding="utf-8") as file:
        config = yaml.safe_load(file)

    return config or {}