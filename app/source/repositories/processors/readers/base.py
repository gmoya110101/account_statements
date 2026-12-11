"""Base class for reader implementations."""

from typing import Any

from app.source.repositories.processors.base import BaseProcessorJob
from app.source.repositories.processors.readers.schema import BaseReaderJobSettings
    

class BaseReaderJob(BaseProcessorJob):
    def __init__(self, settings:  BaseReaderJobSettings | dict, **kwargs: Any):
        super().__init__(settings=settings, **kwargs)
        self.settings: BaseReaderJobSettings

    def execute(
        self,
        **_kwargs: Any,
    ) -> Any:
        """Execute the action job."""
        raise NotImplementedError(f"{self}: execute method not implemented.")
