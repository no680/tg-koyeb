import asyncio
import os
from telethon import TelegramClient
from telethon.sessions import StringSession

API_ID = int(os.environ["API_ID"])
API_HASH = os.environ["API_HASH"]
SESSION = os.environ["SESSION"]
CHANNELS = os.environ["CHANNELS"].split(",")

async def main():
    client = TelegramClient(StringSession(SESSION), API_ID, API_HASH)
    await client.start()

    me = await client.get_me()

    for ch in CHANNELS:
        ch = ch.strip()
        print("Checking:", ch)

        async for msg in client.iter_messages(ch, limit=50):
            if msg.media:
                await client.send_file(
                    me.id,
                    msg.media,
                    caption=msg.text or ""
                )
                await asyncio.sleep(1)

    await client.disconnect()
    print("DONE")

asyncio.run(main())
