from src.core.base_sink import BaseSink


class WeatherGoldSink(BaseSink):
    def sink(self, data):
        gold_table = self.config["storage"]["gold_table"]

        query = f"""
        INSERT INTO {gold_table} (
            city,
            hour,
            avg_temperature,
            avg_humidity,
            avg_wind_speed
        )
        VALUES (%s, %s, %s, %s, %s)
        ON CONFLICT (city, hour)
        DO UPDATE SET
            avg_temperature = EXCLUDED.avg_temperature,
            avg_humidity = EXCLUDED.avg_humidity,
            avg_wind_speed = EXCLUDED.avg_wind_speed;
        """

        for row in data:
            params = (
                row["city"],
                row["hour"],
                row["avg_temperature"],
                row["avg_humidity"],
                row["avg_wind_speed"],
            )

            self.db.execute(query, params)
