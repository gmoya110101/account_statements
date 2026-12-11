"""Base class for processor implementations."""

from typing import Any

from app.source.repositories.base.models import Debtor
from app.source.repositories.processors.base import BaseProcessorJob
from app.source.repositories.processors.readers.postgres.job import PostgresReaderJob
from app.source.repositories.processors.schema import BaseProcessorJobSettings
from app.source.repositories.processors.sender.telegram.job import (
    TelegramSenderJob,
)

SENTENCE="iddebtor IN"

class BaseExecutorJob(BaseProcessorJob):
    def __init__(self, settings: BaseProcessorJobSettings | dict, **kwargs: Any):
        super().__init__(settings=settings, **kwargs)
        self.settings: BaseProcessorJobSettings
        self.sender: TelegramSenderJob = self._set_sender()
        self.reader: PostgresReaderJob = self._set_reader()

    def _set_sender(self) -> TelegramSenderJob:
            """Set the sender job."""
            return TelegramSenderJob(settings=self.settings.sender)

    def _set_reader(self) -> PostgresReaderJob:
        """Set the reader job."""
        return PostgresReaderJob(settings=self.settings.reader)

    def _get_debtors(self, debtor_ids: list[int]) -> list[Debtor]:
        """Get debtor objects based on their IDs."""
        def _parse_debtors(debtors: list[dict]) -> list[Debtor]:
            """Parse dicts into debtor objects."""
            self.logger(
                f"{self}: Parsing {len(debtors)} debtor records.",
                level="DEBUG"
                )
            return [Debtor.model_validate(debtor) for debtor in debtors]
        self.logger(f"{self}: Fetching debtors with IDs: {debtor_ids}")
        where_clause = f"{SENTENCE} ({','.join(str(id) for id in debtor_ids)})"
        debtors = self.reader.execute(where_clause=where_clause)
        self.logger(f"{self}: Fetched {len(debtors)} debtors.")
        return _parse_debtors(debtors=debtors)

    def execute(
        self,
        debtor_ids: list[int],
        **_kwargs: Any,
    ) -> None:
        """Execute the executor job."""

        if not debtor_ids:
            self.logger(f"{self}: No debtors to process.", level="warning")
            return

        self.logger(f"{self}: Executor job started.")
        debtors = self._get_debtors(debtor_ids=debtor_ids)
        self._process(debtors=debtors)
        self.logger(f"{self}: Debtors: {len(debtors)}")
        self.logger(f"{self}: Executor job completed.")