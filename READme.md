# WeatherWatch ETL

## Project Overview
WeatherWatch ETL is an end-to-end pipeline that fetches weather data from the OpenWeatherMap API, performs transformations, and stores it in a Postgres database using a **medallion architecture**:

- **Bronze Layer**: Raw JSON ingestion
- **Silver Layer**: Cleaned, structured weather data
- **Gold Layer**: Aggregated hourly metrics per city

Data is orchestrated with **Apache Airflow** and visualized using **Superset** dashboards.

---

## Features

- **API Ingestion**: Fetch weather data for multiple cities hourly.
- **Medallion Architecture**: Bronze → Silver → Gold
- **Python OOP & Modular Design**: Base classes for pipelines, transformers, and sinks.
- **Airflow DAG**: Fully orchestrated, scheduled ETL with retries.
- **Superset Visualizations**:  
  - 3 Basic Charts: Temperature, Humidity, Wind Speed by City  
  - 2 Advanced Charts: Hourly Temperature Trends, Temperature vs Humidity Heatmap
- **Structured Logging**: Logs with timestamps and levels.
- **Idempotency**: Upserts prevent duplicate entries.
- **Config & Secrets Management**: `.env` injection for API keys and database credentials.

---

## Tech Stack

- Python 3.10+
- Apache Airflow
- PostgreSQL
- Superset
- OpenWeatherMap API
- Docker & Docker Compose
- YAML configuration for pipelines

---

## Project Structure
├── dags/
│ └── weatherwatch_dag.py
├── docker/
│ ├── airflow/
│ ├── postgres/
│ └── superset/
├── src/
│ ├── config/
│ │ ├── loader.py
│ │ └── weather_pipeline.yaml
│ ├── core/
│ │ ├── base_pipeline.py
│ │ ├── base_sink.py
│ │ ├── base_source.py
│ │ └── base_transformer.py
│ ├── infrastructure/
│ │ ├── database/
│ │ ├── source/
│ │ └── transformations/
│ ├── pipelines/
│ └── utils/
│ └── logger.py
│ └── superset_config.py
└── docker-compose.yaml


---

## Setup & Run

1. **Clone the repo**:

```bash
git clone <repo-url>
cd WeatherWatch-ETL

2. Create .env file:
OPENWEATHERMAP_API_KEY=your_api_key
POSTGRES_USER=weather
POSTGRES_PASSWORD=weather
POSTGRES_DB=weatherwatch
POSTGRES_HOST=postgres

3. Start services via Docker Compose:
docker-compose up -d
Airflow UI: http://localhost:8080

Superset UI: http://localhost:8088

Trigger DAG:

Airflow UI → DAGs → weatherwatch_pipeline → Trigger

Superset Visualization:

Log in (admin/admin)

Create datasets for Silver & Gold tables

Build charts & dashboards as described above

Future Improvements

Incremental Gold aggregation for scalability

Streaming ingestion via Kafka

Data quality checks (Great Expectations)

Deploy to cloud data warehouse (Snowflake / BigQuery)

Historical analytics with SCD Type 2