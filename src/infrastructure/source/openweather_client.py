import requests
from typing import Dict


class OpenWeatherClient:
    def __init__(self, config):
        source = config["source"]

        self.base_url = source["base_url"]
        self.endpoint = source["endpoint"]
        self.api_key = source["api_key"]
        self.units = source["units"]
        self.timeout = source["timeout"]

    def fetch_weather(self, city: str) -> Dict:
        url = f"{self.base_url}{self.endpoint}"

        params = {
            "q": city,
            "appid": self.api_key,
            "units": self.units,
        }
        response = requests.get(url, params=params, timeout=self.timeout)
        response.raise_for_status()
        return response.json()
