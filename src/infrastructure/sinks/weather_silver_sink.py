from src.core.base_sink import BaseSink


class WeatherSilverSink(BaseSink):
    def sink(self, data: dict) -> None:
        silver_table = self.config["storage"]["silver_table"]

        query = f"""
            INSERT INTO {silver_table} (
            city, country,
            temperature, feels_like, temp_min, temp_max,
            humidity, pressure,
            wind_speed, cloud_coverage, visibility,
            weather_main, weather_description,
            observation_time
        )
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        params = (
            data["city"],
            data["country"],
            data["temperature"],
            data["feels_like"],
            data["temp_min"],
            data["temp_max"],
            data["humidity"],
            data["pressure"],
            data["wind_speed"],
            data["cloud_coverage"],
            data["visibility"],
            data["weather_main"],
            data["weather_description"],
            data["observation_time"],
        )

        self.db.execute(query, params)
