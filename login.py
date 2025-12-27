from telethon import TelegramClient

api_id = 26294358
api_hash = "640f55463aa3456548dff1f5d07f6cc5"

client = TelegramClient("user", api_id, api_hash)
client.start()
print("LOGIN OK")
client.disconnect()
