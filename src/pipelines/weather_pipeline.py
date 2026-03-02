import json
import time

from src.infrastructure.source.openweather_client import OpenWeatherClient
from src.core.base_pipeline import BasePipeline
from src.infrastructure.database.schema_manager import SchemaManager
from src.infrastructure.database.postgres_client import PostgresClient
from src.infrastructure.transformations.weather_silver_transformer import (
    WeatherSilverTransformation,
)
from src.infrastructure.sinks.weather_silver_sink import WeatherSilverSink
from src.infrastructure.transformations.weather_gold_transformer import (
    WeatherGoldTransformer,
)
from src.infrastructure.sinks.weather_gold_sink import WeatherGoldSink


class WeatherPipeline(BasePipeline):
    def __init__(self, config: dict, logger):
        self.config = config
        self.logger = logger

    def validate_config(self):
        required_fields = self.config["validation"]["required_source_fields"]

        for field in required_fields:
            if field not in self.config["source"]:
                raise ValueError(f"Missing required source field in config: {field}")

    def run(self) -> None:
        self.logger.info("Running Weather Pipeline")

        self.validate_config()
        self.logger.info("Config Validation successfull")

        db_client = PostgresClient(self.config)
        schema_manager = SchemaManager(db_client)

        storage_config = self.config["storage"]

        schema_manager.create_tables(
            bronze=storage_config["bronze_table"],
            silver=storage_config["silver_table"],
            gold=storage_config["gold_table"],
        )
        self.logger.info("Tables created successfully.")

        weather_client = OpenWeatherClient(self.config)

        transformer = WeatherSilverTransformation(self.config, self.logger )
        silver_sink = WeatherSilverSink(self.config, self.logger,db_client)

        cities = self.config["source"]["cities"]
        max_requests = self.config["source"].get("max_requests_per_run", len(cities))

        sleep_time = self.config["source"].get("sleep_time_between_requests", 2)
        bronze_table = storage_config["bronze_table"]

        self.logger.info("Gold aggregation completed")
        proceed = 0

        for city in cities:
            if proceed >= max_requests:
                self.logger.info("Max requests per run reached.")
                break
            try:
                self.logger.info(f"Fetching weather data for {city}")
                weather_data = weather_client.fetch_weather(city)
                self.logger.info(f"Weather raw response: {weather_data}")
                # Bronze
                insert_query = f"""
                insert into {bronze_table} (city, raw_payload)
                values (%s, %s)
                """

                db_client.execute(
                    insert_query,
                    (city, json.dumps(weather_data)),
                )
                self.logger.info(f"Inserted weather data for {city} into bronze table.")
                # Silver
                transformed_data = transformer.transform(weather_data)
                silver_sink.sink(transformed_data)
                self.logger.info(
                    f"Transformed and inserted weather data for {city} into silver table."
                )

                proceed += 1
                time.sleep(sleep_time)

            except Exception as e:
                self.logger.error(f"Error fetching weather data for {city}: {e}")

        aggregation_query = f"""
        SELECT
            city,
            DATE_TRUNC('hour', observation_time) AS hour,
            AVG(temperature) AS avg_temperature,
            AVG(humidity) AS avg_humidity,
            AVG(wind_speed) AS avg_wind_speed
        FROM {storage_config["silver_table"]}
        GROUP BY city, hour
        """
        gold_rows = db_client.execute(aggregation_query)
        gold_transformer = WeatherGoldTransformer(self.config, self.logger)
        gold_sink = WeatherGoldSink(self.config, self.logger, db_client)

        transformed_gold = gold_transformer.transform(gold_rows)
        gold_sink.sink(transformed_gold)
        self.logger.info(
            "Transformed and inserted aggregated weather data into gold table."
        )

        db_client.close()
        self.logger.info(
            f"Bronze ingestion completed. Total records inserted: {proceed}"
        )
        self.logger.info("WeatherPipeline finished.")
