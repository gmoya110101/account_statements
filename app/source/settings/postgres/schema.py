"""PostgreSQL application settings schema."""

from app.source.settings.base import BaseAppSettings


class PostgresSettings(BaseAppSettings, env_prefix="POSTGRES_"):
    """Connection and table settings for PostgreSQL."""

    HOST: str
    PORT: int
    USER: str
    PASSWORD: str
    DATABASE: str
    SSL_MODE: str
    SCHEMA: str
    TABLE: str
