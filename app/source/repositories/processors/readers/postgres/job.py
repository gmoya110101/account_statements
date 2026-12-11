"""PostgreSQL reader job."""

from psycopg2.extras import RealDictCursor

from app.source.repositories.connections.postgres.job import PostgresConnectionJob
from app.source.repositories.processors.readers.base import BaseReaderJob
from app.source.repositories.processors.readers.postgres.schema import (
    PostgresReaderJobSettings,
)


class PostgresReaderJob(BaseReaderJob):
    def __init__(self, settings: PostgresReaderJobSettings | dict):
        """Initialize the PostgreSQL reader job."""

        super().__init__(settings)
        self.settings: PostgresReaderJobSettings
        self.connection = self._set_connection()

    def _set_connection(self)->PostgresConnectionJob:
        return PostgresConnectionJob(settings=self.settings.connection)

    def _get_data_statement(self, table_name: str, where_clause: str = "")->str:
        """Get the SQL statement for fetching data from a table."""
        base_query = ("SELECT * " f"FROM {table_name}")
        if where_clause:
            return  (f"{base_query} " 
                     f"WHERE {where_clause}")
        return base_query

    def _get_data(self, where_clause: str = "")->list[dict]:
        """Get data from the PostgreSQL database."""
        full_table_name = self.settings.full_table_name
        self.logger(f"{self}: Fetching data from table: {full_table_name}")
        conn = self.connection.execute()

        try:
            with conn.cursor(cursor_factory=RealDictCursor) as cursor:
                query = self._get_data_statement(
                    table_name=full_table_name,
                    where_clause=where_clause
                )
                cursor.execute(query=query)
                data = cursor.fetchall()
                self.logger(f"{self}: Fetched {len(data)} rows from table: {full_table_name}")
        finally:
            self.logger(f"{self}: Finished fetching data from table: {full_table_name}")
            conn.close()

        return data

    def execute(self, where_clause: str = ""):
        """Execute the job."""
        return self._get_data(where_clause=where_clause)
