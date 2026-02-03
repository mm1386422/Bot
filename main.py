import random
from rubpy.bot import BotClient, filters
from rubpy.bot.models import Update
from rubpy.bot.enums import ChatKeypadTypeEnum

app = BotClient('GHHHB0QPEXTKZZJKWJPMFTYRTHLIKQALUWALRARFLFCBYBNDEKEBADIUMHVNPQXN')

ABOUT_TEXT = "من محسن هستم"
HELP_TEXT = "برای شروع استارت کنید"

RANDOM_REPLIES = [
    "به گوشم",
    "بله؟"
]

# دکمه‌های شیشه‌ای
def main_menu():
    return {
        "rows": [
            [
                {"id": "about_btn", "type": "Simple", "button_text": "درباره ما"},
                {"id": "help_btn", "type": "Simple", "button_text": "راهنما"}
            ]
        ]
    }

# استارت: هم /start هم کلمه "محسن" 
@app.on_update(filters.private & (filters.commands("start") | filters.text("محسن")))
async def on_start(client: BotClient, update: Update):
    await update.reply(
        "سلام، یکی از گزینه‌ها رو انتخاب کن:",
        chat_keypad=main_menu(),
        chat_keypad_type=ChatKeypadTypeEnum.NEW,
    )

# دکمه درباره ما
@app.on_update(filters.private & filters.button("about_btn"))
async def on_about(client: BotClient, update: Update):
    await update.reply(
        ABOUT_TEXT,
        chat_keypad=main_menu(),
        chat_keypad_type=ChatKeypadTypeEnum.NEW,
    )

# دکمه راهنما
@app.on_update(filters.private & filters.button("help_btn"))
async def on_help(client: BotClient, update: Update):
    await update.reply(
        HELP_TEXT,
        chat_keypad=main_menu(),
        chat_keypad_type=ChatKeypadTypeEnum.NEW,
    )

# گروه: ریپلای روی "محسن"
@app.on_update(filters.group)
async def on_group_reply(client: BotClient, update: Update):
    if not update.new_message or not update.new_message.reply_to_message:
        return
        
    replied_msg = update.new_message.reply_to_message
    if replied_msg.text and replied_msg.text.strip() == "محسن":
        await update.reply(random.choice(RANDOM_REPLIES))

app.run()