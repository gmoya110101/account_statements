# Account Statements

A Python application that reads debtor records from PostgreSQL, downloads
account statement images from Grafana, and sends them through Telegram. It
also includes a use case for notifying debtors about their next payment date.

## Requirements

- Python 3.11 or later.
- Access to a PostgreSQL database.
- An HTTP-accessible Grafana dashboard and a token with permission to query it.
- A Telegram bot and the recipients' chat IDs.

## Installation

From the repository root, create and activate a virtual environment, then
install the project dependencies:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r app/requirements.txt
```

On Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r app/requirements.txt
```

## Configuration

The application loads configuration from a `.env` file in the repository
root. Create it from the example template:

```bash
cp .env.example .env
```

Fill in the values in `.env`. Do not commit this file or share its tokens and
passwords.

For help creating a Telegram bot, finding a chat ID, and sending a test
message, see the [Telegram setup guide](docs/TELEGRAM.md).

| Variable | Description |
| --- | --- |
| `GRAFANA_URL` | Grafana endpoint URL that returns the dashboard image. |
| `GRAFANA_TOKEN` | Grafana access token. |
| `TELEGRAM_URL` | Telegram API base URL. It must include the `{TOKEN}` placeholder, for example `https://api.telegram.org/bot{TOKEN}`. |
| `TELEGRAM_ENDPOINT` | Telegram endpoint: `/sendPhoto` for account statements or `/sendMessage` for notifications. |
| `TELEGRAM_TOKEN` | Telegram bot token. |
| `TELEGRAM_MESSAGE` | Message template. Account statements support `{DEBTOR_NAME}`; notifications support `{DEBTOR_NAME}` and `{PAYMENT_DATE}`. |
| `POSTGRES_HOST` | PostgreSQL server host. |
| `POSTGRES_PORT` | PostgreSQL server port, usually `5432`. |
| `POSTGRES_USER` | Database user. |
| `POSTGRES_PASSWORD` | Database password. |
| `POSTGRES_DATABASE` | Database name. |
| `POSTGRES_SSL_MODE` | PostgreSQL SSL mode, such as `disable` or `require`, depending on the server. |
| `POSTGRES_SCHEMA` | Schema containing the debtor table. |
| `POSTGRES_TABLE` | Debtor table name. |
| `GLOBAL_DEBTORS` | JSON list of debtor IDs to process, for example `[1,2,3]`. |

The configured table must contain the columns `iddebtor`, `firstname`, and
`chat_id`. The application filters rows by `iddebtor`, maps `firstname` to the
debtor's name, and uses `chat_id` as the Telegram recipient.

**Important:** both use cases currently share `TELEGRAM_ENDPOINT` and
`TELEGRAM_MESSAGE`, even though Telegram requires different endpoints and
payload fields. `sendPhoto` sends the image with the message as a caption,
while `sendMessage` sends text directly. Configure these two variables for
the use case you are about to run. The account statement template must contain
`{DEBTOR_NAME}`; the notification template must also contain `{PAYMENT_DATE}`.

## Running the application

Run commands from the repository root with the virtual environment activated
and `.env` configured.

### Send account statements

Set `TELEGRAM_ENDPOINT=/sendPhoto` and set `TELEGRAM_MESSAGE` to a template
containing `{DEBTOR_NAME}`, then run:

```bash
python -m app.source.use_cases.account_statements
```

The application reads the debtor IDs in `GLOBAL_DEBTORS` from PostgreSQL,
requests an image from Grafana for each debtor, and sends the image and its
caption through Telegram.

### Send payment notifications

Set `TELEGRAM_ENDPOINT=/sendMessage` and set `TELEGRAM_MESSAGE` to a template
containing `{DEBTOR_NAME}` and `{PAYMENT_DATE}`, then run:

```bash
python -m app.source.use_cases.notifier
```

The calculated payment date is the 8th of the current month if the current
date is on or before the 8th; otherwise, it is the 8th of the following month.
The application sends a text message to each debtor.

## Flowcharts

The following flowcharts illustrate the steps performed by each use case.

### Account statement processing

![Flowchart for account statement processing](docs/img/account_statement.png)

### Payment notifications

![Flowchart for sending payment notifications](docs/img/payment_notifications.png)

## Class diagram

![image](docs/img/classes_diagram.png)


## Troubleshooting

- **`python` is not found or `.venv/bin/python` does not exist:** recreate the
  virtual environment using the installation steps and activate it before
  running the application.
- **PostgreSQL connection errors:** check the host, port, credentials,
  database, schema, table, and SSL mode in `.env`.
- **Grafana HTTP errors:** check the endpoint URL, token, and that Grafana can
  render the requested image.
- **Telegram returns `message text is empty`:** make sure the endpoint matches
  the use case. Use `/sendPhoto` for account statements and `/sendMessage` for
  text notifications. Also check that `TELEGRAM_MESSAGE` is not empty.
