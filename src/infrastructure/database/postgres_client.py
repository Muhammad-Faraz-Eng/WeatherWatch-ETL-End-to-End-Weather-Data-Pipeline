import psycopg2


class PostgresClient:
    def __init__(self, config: dict):
        self.config = config["database"]

        self.conn = psycopg2.connect(
            host=self.config["host"],
            port=self.config["port"],
            database=self.config["database"],
            user=self.config["user"],
            password=self.config["password"],
        )
        self.conn.autocommit = True

    def execute(self, query: str, params=None):
        with self.conn.cursor() as cur:
            cur.execute(query, params)
            if cur.description is None:
                # DDL (CREATE TABLE) or DML (INSERT/UPDATE/DELETE) — no result set
                return []
            columns = [desc[0] for desc in cur.description]
            rows = cur.fetchall()
            return [dict(zip(columns, row)) for row in rows]

    def close(self):
        self.conn.close()
