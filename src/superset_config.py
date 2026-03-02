import os

SQLALCHEMY_DATABASE_URI = (
    "postgresql+psycopg2://airflow:airflow@postgres:5432/superset"
)

SECRET_KEY = os.getenv("SUPERSET_SECRET_KEY")

FEATURE_FLAGS = {
    "ENABLE_TEMPLATE_PROCESSING": True,
}