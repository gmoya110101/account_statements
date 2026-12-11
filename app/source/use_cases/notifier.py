import argparse

from dotenv import load_dotenv

from app.source.app_settings import settings
from app.source.repositories.processors.executors.notifier.job import (
    NotifierJob,
)

load_dotenv()

parser = argparse.ArgumentParser(
    description="Executes Notifier job.",
)

def main() -> None:
    """Main function for the executor use case."""

    telegram_base_url = settings.telegram.URL
    telegram_endpoint = settings.telegram.ENDPOINT
    telegram_token = settings.telegram.TOKEN
    telegram_message = settings.telegram.MESSAGE

    debtors = settings.global_vars.DEBTORS

    job = NotifierJob(
        settings={
            "sender": {
                "base_url": telegram_base_url,
                "endpoint": telegram_endpoint,
                "token": telegram_token,
                "message": telegram_message,
            },
            "reader":{
                "connection":{
                    "host": settings.postgres.HOST,
                    "port": settings.postgres.PORT,
                    "user": settings.postgres.USER,
                    "password": settings.postgres.PASSWORD,
                    "database": settings.postgres.DATABASE,
                    "sslmode": settings.postgres.SSL_MODE
                },
                "table": settings.postgres.TABLE,
                "schema_name": settings.postgres.SCHEMA
            }
        }
    )
    job.execute(debtor_ids=debtors)

if __name__ == "__main__":
    """Execute the notifier job."""
    main()