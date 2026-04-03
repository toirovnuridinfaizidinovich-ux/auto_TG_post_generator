from telegram import Bot

TOKEN = "8557749796:AAG-pE6MBmprGnHmmqtqEiSsSmBaOUpEegw"
CHAT_ID = "-1002858420977"

bot = Bot(TOKEN)

def send_to_telegram(text: str, image_path: str | None = None):
    if image_path:
        with open(image_path, "rb") as photo:
            bot.send_photo(
                chat_id=CHAT_ID,
                photo=photo,
                caption=text,
                parse_mode="HTML",
            )
    else:
        bot.send_message(
            chat_id=CHAT_ID,
            text=text,
            parse_mode="HTML",
        )
