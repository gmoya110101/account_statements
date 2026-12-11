"""Base class for sender implementations."""

from typing import Any

from app.source.repositories.processors.base import BaseProcessorJob
from app.source.repositories.processors.sender.schema import BaseSenderJobSettings


class BaseSenderJob(BaseProcessorJob):
    def __init__(self, settings: BaseSenderJobSettings | dict, **kwargs: Any):
        super().__init__(settings=settings, **kwargs)
        self.settings: BaseSenderJobSettings

    def execute(
        self,
        **_kwargs: Any,
    ) -> Any:
        """Execute the action job."""
        raise NotImplementedError(f"{self}: execute method not implemented.")
