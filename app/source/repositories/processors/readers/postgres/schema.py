"""PostgreSQL reader job settings."""

from pydantic import computed_field

from app.source.repositories.connections.postgres.schema import (
    PostgresConnectionJobSettings,
)
from app.source.repositories.processors.readers.schema import BaseReaderJobSettings


class PostgresReaderJobSettings(BaseReaderJobSettings):
    """PostgreSQL reader job settings."""

    connection: PostgresConnectionJobSettings = PostgresConnectionJobSettings()
    """PostgreSQL connection settings."""
    schema_name:str = "public"
    """The schema to read from."""
    table:str = "some_table"
    """The name of the table to read from."""

    @computed_field
    @property
    def full_table_name(self)->str:
        """Return the full table name with schema."""
        return f"{self.schema_name}.{self.table}"
