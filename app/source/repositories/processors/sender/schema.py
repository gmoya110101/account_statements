"""Schema for sender implementations."""

from app.source.repositories.processors.schema import BaseProcessorJobSettings


class BaseSenderJobSettings(BaseProcessorJobSettings):
    """Base schema for sender job settings."""
