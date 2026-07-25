from pyrogram import Client, filters
from datetime import datetime, timedelta
import json
import os

api_id = 22292632
api_hash = "769f82674788e3cbda6e9923861886d9"

app = Client(
    "my_account",
    api_id=api_id,
    api_hash=api_hash
)

FILE = "offline.json"

if os.path.exists(FILE):
    with open(FILE, "r", encoding="utf-8") as f:
        data = json.load(f)
else:
    data = {
        "enabled": True,
        "message": "سلام 👋\n\nفعلاً آفلاین هستم.\nبه محض اینکه آنلاین بشم پاسخ میدم. ❤️",
        "minutes": 10
    }

last_reply = {}
def save():
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)


@app.on_message(filters.me & filters.text)
async def commands(client, message):
    text = message.text.strip()

    if text == ".پیام آفلاینی روشن":
        data["enabled"] = True
        save()
        await message.edit("✅ پیام آفلاینی روشن شد.")
        return

    if text == ".پیام آفلاینی خاموش":
        data["enabled"] = False
        save()
        await message.edit("❌ پیام آفلاینی خاموش شد.")
        return

    if text.startswith(".تغییر متن آفلاینی "):
        data["message"] = text.replace(".تغییر متن آفلاینی ", "", 1)
        save()
        await message.edit("✅ متن آفلاینی تغییر کرد.")
        return

    if text.startswith(".زمان آفلاینی "):
        try:
            data["minutes"] = int(text.split(" ")[2])
            save()
            await message.edit(f"✅ زمان روی {data['minutes']} دقیقه تنظیم شد.")
        except:
            await message.edit("❌ مثال:\n.زمان آفلاینی 10")
@app.on_message(filters.private & filters.incoming)
async def auto_reply(client, message):
    if not data["enabled"]:
        return

    if not message.from_user:
        return

    if message.from_user.is_bot:
        return

    if message.outgoing:
        return

    user_id = message.from_user.id
    now = datetime.now()

    if user_id not in last_reply:
        await message.reply_text(data["message"])
        last_reply[user_id] = now
        return

    diff = now - last_reply[user_id]

    if diff >= timedelta(minutes=data["minutes"]):
        await message.reply_text(data["message"])
        last_reply[user_id] = now
app.run()
