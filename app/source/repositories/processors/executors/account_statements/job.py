"""Job for downloading dashboard images and sending them via Telegram."""

from app.source.repositories.base.models import Debtor
from app.source.repositories.commons.utils import (
    create_local_dir,
    current_datetime,
    save_file_in_local,
)
from app.source.repositories.processors.downloader.job import DownloaderJob
from app.source.repositories.processors.executors.account_statements.schema import (
    AccountStatementJobSettings,
)
from app.source.repositories.processors.executors.base import BaseExecutorJob
from app.source.repositories.processors.sender.telegram.models import (
    DataModel,
    FilesModel,
)

_DATE_FORMAT = "%Y-%m-%d"


class AccountStatementJob(BaseExecutorJob):
    def __init__(self, settings: AccountStatementJobSettings | dict):
        super().__init__(settings)
        self.settings: AccountStatementJobSettings
        self.downloader: DownloaderJob = self._set_downloader()

    def _set_downloader(self) -> DownloaderJob:
        """Set the downloader job."""
        return DownloaderJob(settings=self.settings.downloader)

    def _save_image_in_local(self, image: bytes, debtor_name: str) -> None:
        """Save the downloaded image in local storage."""

        base_path = self.settings.save_local.path
        path = base_path / current_datetime().strftime(format=_DATE_FORMAT)

        create_local_dir(path)
        self.logger(f"{self}: Saving image for debtor {debtor_name} in {path}.")
        full_path = path / f"{debtor_name}.jpg"
        save_file_in_local(full_path, image)

    def _send_message(self, debtor: Debtor, image: bytes) -> None:
        """Send a message via Telegram."""
        message = self.settings.sender.message
        message = message.format(DEBTOR_NAME=debtor.name)
        files = FilesModel(photo=image)
        files = files.model_dump()
        data = DataModel(chat_id=debtor.chat_id, caption=message)
        data = data.model_dump(exclude_defaults=True)
        self.sender.execute(files=files, data=data)
        self.logger(f"{self}: Message sent for debtor {debtor.name}.")

    def _process(self, debtors: list[Debtor]) -> None:
        """Process the executor job."""
        if not debtors:
            self.logger(f"{self}: No debtors to process.", level="warning")
            return

        self.logger(f"{self}: Processing {len(debtors)} debtors.")
        for debtor in debtors:
            self.logger(f"{self}: Processing debtor {debtor}.")
            image = self.downloader.execute(
                debtor=debtor.name,
            )
            if self.settings.save_local:
                self._save_image_in_local(image=image, debtor_name=debtor.name)
                continue
            self._send_message(debtor=debtor, image=image)
