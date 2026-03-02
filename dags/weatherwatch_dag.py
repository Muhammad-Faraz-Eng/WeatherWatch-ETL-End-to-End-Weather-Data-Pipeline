from datetime import datetime
from airflow import DAG
from airflow.decorators import task

from src.config.loader import ConfigLoader
from src.utils.logger import setup_logger
from src.pipelines.weather_pipeline import WeatherPipeline


config_loader = ConfigLoader("src/config/weather_pipeline.yaml")
config = config_loader.load()
logger = setup_logger("weather")

dag_schedule = config.get("pipeline", {}).get("schedule", "@hourly")

with DAG(
    dag_id=config.get("pipeline", {}).get("name", "weatherwatch_pipeline"),
    start_date=datetime(2023, 1, 1),
    schedule_interval=dag_schedule,
    catchup=False,
    tags=["weather", "etl"],
) as dag:

    @task
    def run_weather_pipeline():
        pipeline = WeatherPipeline(config, logger)
        pipeline.run()

    run_weather_pipeline()
