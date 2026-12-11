"""Executor use case for processing jobs."""

from app.source.app_settings import settings
from app.source.repositories.processors.executors.account_statements.job import (
    AccountStatementJob,
)


def main() -> None:
    """Main function for the executor use case."""
    grafana_url = settings.grafana.URL
    grafana_token = settings.grafana.TOKEN

    telegram_base_url = settings.telegram.URL
    telegram_endpoint = settings.telegram.ENDPOINT
    telegram_token = settings.telegram.TOKEN
    telegram_message = settings.telegram.MESSAGE
    debtor_ids = settings.global_vars.DEBTORS

    job = AccountStatementJob(
        settings={
            "downloader": {
                "url": grafana_url,
                "token": grafana_token,
            },
            "sender": {
                "base_url": telegram_base_url,
                "endpoint": telegram_endpoint,
                "token": telegram_token,
                "message": telegram_message,
            },
            "reader": {
                "connection": {
                    "host": settings.postgres.HOST,
                    "port": settings.postgres.PORT,
                    "user": settings.postgres.USER,
                    "password": settings.postgres.PASSWORD,
                    "database": settings.postgres.DATABASE,
                    "sslmode": settings.postgres.SSL_MODE,
                },
                "table": settings.postgres.TABLE,
                "schema_name": settings.postgres.SCHEMA,
            },
        }
    )
    job.execute(debtor_ids=debtor_ids)


if __name__ == "__main__":
    """Execute the account statement job."""
    main()
