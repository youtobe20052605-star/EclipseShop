from telegram import (
    Update,
    ReplyKeyboardMarkup
)

from telegram.ext import (
    ContextTypes
)

from config import (
    CHANNEL_USERNAME
)

from database import (
    save_user
)

# =========================
# START
# =========================

async def start(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    user = update.effective_user

    save_user(
        user.id,
        user.username
    )

    text = f"""
🌑 <b>Eclipse Shop V22</b>

💎 MLBB Diamond
⭐ Telegram Stars
👑 Premium Service

━━━━━━━━━━━━━━

📢 Channel:
{CHANNEL_USERNAME}

⚡ Professional Anime Marketplace
"""

    menu = [
        ["💎 Olmos", "⭐ Stars"],
        ["👑 Premium", "📦 Buyurtma"],
        ["👤 Profil", "📜 History"],
        ["💰 Balans", "📞 Admin"]
    ]

    reply_markup = ReplyKeyboardMarkup(
        menu,
        resize_keyboard=True
    )

    await update.message.reply_photo(
        photo="https://i.imgur.com/8cP9GQK.jpeg",

        caption=text,

        parse_mode="HTML",

        reply_markup=reply_markup
    )
