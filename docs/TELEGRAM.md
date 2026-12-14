# Configure Telegram

To send messages through the Telegram Bot API, create a bot, obtain the
destination conversation ID (`chat_id`), and make an HTTP request to the
appropriate method.

## Requirements

- A Telegram account.
- Access to Telegram from the mobile, desktop, or web app.
- An environment for making HTTP requests, such as `curl` or Python.

## 1. Create a bot and get its token

**BotFather** is Telegram's official bot for creating and managing other bots.
You can register a new bot through BotFather and configure details such as its
name, username, and description. BotFather does not send messages on behalf of
your application; your application uses the token it provides to access the
Bot API.

1. In Telegram, search for **[@BotFather](https://t.me/BotFather)** and open
   the verified account.
2. Send `/newbot` and follow the instructions to choose a display name and a
   username. The username must end in `bot`.
3. BotFather will reply with an access token. It looks similar to
   `123456789:ABCdefGhIJKlmNoPQRsTUVwxyZ`.
4. Treat the token like a password. Anyone who has it can control your bot.

Do not publish the token or include it in source code, screenshots, or the
repository. For this project, store it in `.env` as `TELEGRAM_TOKEN`. If it is
exposed, revoke it or generate a new one through BotFather.

## 2. Get the destination `chat_id`

The `chat_id` identifies the conversation where the message will be sent: a
private chat, group, or channel.

1. Open the bot you just created and send it `/start` or another message. A
   bot cannot start a private conversation with a person on its own.
2. To get a group's ID, add the bot to the group and send a message there.
3. Replace `<TOKEN>` in this URL with your token and open the URL in a browser:

   ```text
   https://api.telegram.org/bot<TOKEN>/getUpdates
   ```

4. In the JSON response, look for `message.chat.id`. For example:

   ```json
   {
     "ok": true,
     "result": [
       {
         "message": {
           "chat": {
             "id": 123456789,
             "type": "private"
           },
           "text": "/start"
         }
       }
     ]
   }
   ```

   In this example, the `chat_id` is `123456789`. Group and channel IDs may be
   negative; copy the value exactly as shown.

`getUpdates` returns updates received by the bot. If `result` is empty, make
sure you sent a message to the correct bot. Do not share the full URL because
it contains your token.

## 3. Send a message over HTTP

The `sendMessage` method requires the `chat_id` and the message text. You can
send a test request with `curl`:

```bash
curl -X POST "https://api.telegram.org/bot<TOKEN>/sendMessage" \
  -H "Content-Type: application/json" \
  -d '{"chat_id":"<CHAT_ID>","text":"Hello from the Telegram Bot API"}'
```

Replace `<TOKEN>` and `<CHAT_ID>` with your values. A successful response
includes `"ok": true`.

You can also call this method from Python using the project's `requests`
dependency:

```python
import requests

token = "YOUR_TELEGRAM_TOKEN"
chat_id = "YOUR_CHAT_ID"
url = f"https://api.telegram.org/bot{token}/sendMessage"

response = requests.post(
    url,
    json={"chat_id": chat_id, "text": "Hello from Python"},
    timeout=30,
)
response.raise_for_status()
print(response.json())
```

In a real application, load the token from an environment variable or `.env`;
do not hard-code it in source code.

## Configure this project

Add these values to the `.env` file in the repository root:

```dotenv
TELEGRAM_URL="https://api.telegram.org/bot{TOKEN}"
TELEGRAM_ENDPOINT="/sendMessage"
TELEGRAM_TOKEN="your_bot_token"
TELEGRAM_MESSAGE="Hello from the account statements app"
```

The application combines `TELEGRAM_URL`, `TELEGRAM_TOKEN`, and
`TELEGRAM_ENDPOINT` to build the API URL. Text messages use the `/sendMessage`
endpoint. To send an account statement image, use `/sendPhoto`; the text is
sent as the photo caption.

The use cases currently share the `TELEGRAM_ENDPOINT` and `TELEGRAM_MESSAGE`
variables. Configure them for the workflow you intend to run. Do not commit
`.env` to the repository.
