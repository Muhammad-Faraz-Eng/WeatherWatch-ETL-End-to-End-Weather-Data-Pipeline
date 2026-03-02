import os
import yaml
from pathlib import Path
from dotenv import load_dotenv
from src.core.exceptions import DataValidationError


class ConfigLoader:
    def __init__(self, config_path: str):
        self.config_path = Path(config_path)

    def load(self) -> dict:
        load_dotenv()

        if not self.config_path.exists():
            raise FileNotFoundError(f"config file not found: {self.config_path}")

        with open(self.config_path, "r") as f:
            config = yaml.safe_load(f)

        self._validate(config)
        self._inject_env(config)

        return config

    def _validate(self, config: dict) -> None:
        required_fields = config.get("validation", {}).get("required_source_fields", [])

        source_config = config.get("source", {})

        for field in required_fields:
            if field not in source_config:
                raise DataValidationError(
                    f"Missing required source field in config: {field}"
                )
        if not source_config.get("cities"):
            raise DataValidationError("Cities list cannot be empty")

    def _inject_env(self, config: dict) -> None:
        api_key = os.getenv("WEATHER_API_KEY")
        db_url = os.getenv("DB_URL")

        if not api_key:
            raise DataValidationError("WEATHER API KEY not set in env")
        if not db_url:
            raise DataValidationError("DB URL not set in env")

        config["secrets"] = {
            "weather_api_key": api_key,
            "db_url": db_url,
        }
