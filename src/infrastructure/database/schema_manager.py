class SchemaManager:
    def __init__(self, db_client):
        self.db = db_client

    def create_tables(self, bronze, silver, gold):
        queries = [
            f"""
            CREATE TABLE IF NOT EXISTS {bronze} (
                id SERIAL PRIMARY KEY,
                city VARCHAR(100),
                raw_payload JSONB,
                ingested_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """,
            f"""
            CREATE TABLE IF NOT EXISTS {silver} (
                id SERIAL PRIMARY KEY,
                city VARCHAR(100),
                country VARCHAR(10),

                temperature FLOAT,
                feels_like FLOAT,
                temp_min FLOAT,
                temp_max FLOAT,

                humidity FLOAT,
                pressure FLOAT,

                wind_speed FLOAT,
                cloud_coverage FLOAT,
                visibility INT,

                weather_main VARCHAR(50),
                weather_description VARCHAR(100),

                observation_time TIMESTAMP,
                processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
            """,
            f"""
            CREATE TABLE IF NOT EXISTS {gold} (
                city VARCHAR(100),
                hour TIMESTAMP,
                avg_temperature FLOAT,
                avg_humidity FLOAT,
                avg_wind_speed FLOAT,
                PRIMARY KEY (city, hour)
            );
            """,
        ]

        for query in queries:
            try:
                self.db.execute(query)
            except Exception as e:
                print(f"Table creation error: {e}")
