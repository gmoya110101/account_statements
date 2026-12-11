"""Schema for processor implementations."""

from app.source.repositories.processors.readers.postgres.schema import (
    PostgresReaderJobSettings,
)
from app.source.repositories.processors.schema import BaseProcessorJobSettings
from app.source.repositories.processors.sender.telegram.schema import (
    TelegramSenderJobSettings,
)


class BaseExecutorJobSettings(BaseProcessorJobSettings):
    """Base schema for executor job settings."""
    sender: TelegramSenderJobSettings = TelegramSenderJobSettings()
    reader: PostgresReaderJobSettings = PostgresReaderJobSettings()
