from datetime import datetime
from src.core.base_transformer import BaseTransformer


class WeatherSilverTransformation(BaseTransformer):
    def transform(self, data: dict) -> dict:
        try:
            transformed = {
                "city": data.get("name"),
                "country": data.get("sys", {}).get("country"),
                "temperature": data.get("main", {}).get("temp"),
                "feels_like": data.get("main", {}).get("feels_like"),
                "temp_min": data.get("main", {}).get("temp_min"),
                "temp_max": data.get("main", {}).get("temp_max"),
                "humidity": data.get("main", {}).get("humidity"),
                "pressure": data.get("main", {}).get("pressure"),
                "wind_speed": data.get("wind", {}).get("speed"),
                "cloud_coverage": data.get("clouds", {}).get("all"),
                "visibility": data.get("visibility"),
                "weather_main": (
                    data.get("weather")[0].get("main")
                    if data.get("weather")
                    else None
                ),
                "weather_description": (
                    data.get("weather")[0].get("description")
                    if data.get("weather")
                    else None
                ),
                "observation_time": datetime.utcfromtimestamp(data.get("dt")),
            }
            return transformed
        except Exception as e:
            self.logger.error(f"Error transforming weather data: {e}")
            raise
