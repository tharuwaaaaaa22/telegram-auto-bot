from telethon import TelegramClient
from telethon.tl.functions.messages import SendMessageRequest
import asyncio
import random
from datetime import datetime

# === Replace with your values ===
api_id = '26606161'
api_hash = '0bbb3ac9a6dc31f21ff4481a8143428c'
phone_number = '+94714602483'
session_name = 'mondisoriya_session'
log_file = 'sent_message_log.txt'
# ================================

# Group usernames (not full URLs)
group_links = [
    'https://t.me/group_links_share_group',
    'https://t.me/linksharesagare',
    'https://t.me/slhottiktok'
]

# Your message to send
message_to_send = """ශ්‍රී ලන්කන් ලීක්ද හොයන්නේ. එන්න මොන්ඩිසෝරිය Channel එකට😍. VIP කියන ඔක්කොම ලීක් අපෙන් Free🥰


⭐️ මොන්ඩිසෝරිය🥵🥵
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0

⭐️ මොන්ඩිසෝරිය🥵🥵
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0

⭐️ මොන්ඩිසෝරිය🥵🥵
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0

⭐️ මොන්ඩිසෝරිය🥵🥵
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0

⭐️ මොන්ඩිසෝරිය🥵🥵
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0

⭐️ මොන්ඩිසෝරිය🥵🥵
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0

⭐️ මොන්ඩිසෝරිය🥵🥵
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0

⭐️ මොන්ඩිසෝරිය🥵🥵
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0

⭐️ මොන්ඩිසෝරිය🥵🥵
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0

⭐️ මොන්ඩිසෝරිය🥵🥵
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0

⭐️ මොන්ඩිසෝරිය🥵🥵
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0

⭐️ මොන්ඩිසෝරිය🥵🥵
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0

⭐️ මොන්ඩිසෝරිය🥵🥵
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0

⭐️ මොන්ඩිසෝරිය🥵🥵
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0

⭐️ මොන්ඩිසෝරිය🥵🥵
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0

⭐️ මොන්ඩිසෝරිය🥵🥵
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0

⭐️ මොන්ඩිසෝරිය🥵🥵
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0

⭐️ මොන්ඩිසෝරිය🥵🥵
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0
✅ https://t.me/mondisoriya0

දැන්ම අපේ Channel එකට සෙට් වෙලා ඉන්න❤️‍🩹❤️‍🩹
"""

client = TelegramClient(session_name, api_id, api_hash)

def log(text):
    timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    entry = f"[{timestamp}] {text}"
    print(entry)
    with open(log_file, 'a', encoding='utf-8') as f:
        f.write(entry + '\n')

async def send_messages_forever():
    await client.start(phone=phone_number)
    log("Logged in and starting loop to send messages...")

    while True:
        for i, group in enumerate(group_links):
            try:
                entity = await client.get_entity(group)
                await client.send_message(entity, message_to_send)
                log(f"✅ Message sent to {group}")
            except Exception as e:
                log(f"❌ Error sending to {group}: {e}")

            # Random delay between 60 and 75 seconds between messages
            if i < len(group_links) - 1:
                delay = random.randint(60, 75)
                log(f"⏳ Waiting {delay}s before next message...")
                await asyncio.sleep(delay)
            else:
                # After last group, wait 100s before restarting loop
                log("🔁 Waiting 100s before restarting loop...")
                await asyncio.sleep(100)

with client:
    client.loop.run_until_complete(send_messages_forever())
