import asyncio, os
from telethon import TelegramClient

api_id = 26294358
api_hash = "640f55463aa3456548dff1f5d07f6cc5"

STATE = "last_id.txt"

def load_last():
    if os.path.exists(STATE):
        with open(STATE) as f:
            return int(f.read().strip())
    return 0

def save_last(x):
    with open(STATE, "w") as f:
        f.write(str(x))

async def main():
    client = TelegramClient("user", api_id, api_hash)
    await client.start()

    me = await client.get_me()
    last_id = load_last()
    new_last = last_id

    with open("channels.txt") as f:
        channels = [c.strip() for c in f if c.strip()]

    for ch in channels:
        print("Checking:", ch)
        async for msg in client.iter_messages(ch, min_id=last_id):
            if msg.media:
                await client.send_file(
                    me.id,
                    msg.media,
                    caption=msg.text or ""
                )
                new_last = max(new_last, msg.id)
                print("Sent:", msg.id)
                await asyncio.sleep(1)

    if new_last > last_id:
        save_last(new_last)

    print("DONE")
    await client.disconnect()

asyncio.run(main())
