"""Schema for PostgreSQL connection."""

from pydantic import model_serializer

from app.source.repositories.base.schema import BaseSettings


class PostgresConnectionJobSettings(BaseSettings):
    """Connection job settings for PostgreSQL."""

    host: str = "localhost"
    """PostgreSQL server host address."""
    port: int = 5432
    """PostgreSQL server port number."""
    database: str = "postgres"
    """Name of the PostgreSQL database to connect to."""
    user: str = "postgres"
    """Username for PostgreSQL authentication."""
    password: str= "postgres"
    """Password for PostgreSQL authentication."""
    sslmode: str = "prefer"
    """SSL mode for PostgreSQL connection."""
    connect_timeout: int | None = 30
    """Connection timeout duration in seconds."""
    options: str = ""
    """Additional connection options."""
    client_init_kwargs: dict = {}  # noqa: RUF012

    @model_serializer(mode="wrap")
    def _serialize(self, handler):
        data = handler(self)
        extra = data.pop("client_init_kwargs", {}) or {}
        return {**data, **extra}