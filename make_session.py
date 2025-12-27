from telethon import TelegramClient
from telethon.sessions import StringSession

api_id = 26294358
api_hash = "640f55463aa3456548dff1f5d07f6cc5"

with TelegramClient(StringSession(), api_id, api_hash) as client:
    print("SESSION STRING:\n")
    print(client.session.save())
