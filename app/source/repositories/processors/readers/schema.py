"""Base schema for reader implementations."""

from app.source.repositories.processors.schema import BaseProcessorJobSettings


class BaseReaderJobSettings(BaseProcessorJobSettings):
    """Base schema for reader job settings."""
    