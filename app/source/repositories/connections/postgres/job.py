"""Connection job for PostgreSQL."""

from contextlib import suppress
from types import TracebackType

import psycopg2

from app.source.repositories.base.base import Base
from app.source.repositories.connections.postgres.schema import (
    PostgresConnectionJobSettings,
)


class PostgresConnectionJob(Base):
    def __init__(self, settings: PostgresConnectionJobSettings | dict):
        """Initialize the PostgreSQL connection job."""

        super().__init__(settings)
        self.settings: PostgresConnectionJobSettings
        self.client: psycopg2.extensions.connection | None = None

    def _do_connection(self) -> psycopg2.extensions.connection:
        """Establish Postgres connection."""

        conn_params = self.settings.model_dump()
        self.logger(f"{self}: Establishing Postgres connection.", level="debug")
        connection = psycopg2.connect(**conn_params)
        self.logger(f"{self}: Postgres connection established successfully.", level="debug")
        return connection

    def _set_client(self) -> psycopg2.extensions.connection:
        """Ensure Postgres client connection is valid, refreshing if necessary."""
        if self.client is not None and self.client.closed != 0:
            self.logger(f"{self}: Existing Postgres connection is closed, reconnecting.", level="debug")
            self.client = None

        if self.client is None:
            self.client = self._do_connection()
        return self.client

    def close(self) -> None:
        """Close current Postgres connection, if any."""
        if self.client is None:
            return

        try:
            if self.client.closed == 0:
                self.client.close()
                self.logger(f"{self}: PostgreSQL connection closed successfully", level="debug")
        except psycopg2.Error as exc:
            self.logger(f"{self}: Failed to close PostgreSQL connection: {exc}", level="warning")
        finally:
            self.client = None

    def __enter__(self) -> psycopg2.extensions.connection:
        """Open and return a Postgres connection for context-manager usage."""
        return self.execute()

    def __exit__(
        self,
        typ: type[BaseException] | None,
        exc: BaseException | None,
        tb: TracebackType | None,
    ) -> None:
        """Ensure the connection is released when leaving context-manager scope."""
        del typ, exc, tb
        self.close()

    def __del__(self) -> None:
        """Best-effort cleanup for non-explicitly closed connections."""
        with suppress(Exception):
            self.close()

    def execute(self) -> psycopg2.extensions.connection:
        """Execute the PostgresConnectionJob to obtain a database connection.

        Returns
        -------
        psycopg2.extensions.connection
            An active PostgreSQL database connection.
        """
        return self._set_client()
