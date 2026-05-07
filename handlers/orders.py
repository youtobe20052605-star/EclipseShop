from telegram import (
    Update,
    InlineKeyboardMarkup,
    InlineKeyboardButton
)

from telegram.ext import (
    ContextTypes
)

from config import (
    CARD_NUMBER,
    ADMIN_ID
)

from database import (
    add_order,
    cursor,
    db
)

import random

# =========================
# TEMP STORAGE
# =========================

user_data = {}

# =========================
# DIAMOND MENU
# =========================

async def diamond_menu(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                "🛒 86 💎",
                callback_data="buy_86"
            )
        ],

        [
            InlineKeyboardButton(
                "🛒 172 💎",
                callback_data="buy_172"
            )
        ],

        [
            InlineKeyboardButton(
                "🛒 257 💎",
                callback_data="buy_257"
            )
        ],

        [
            InlineKeyboardButton(
                "🛒 514 💎",
                callback_data="buy_514"
            )
        ]
    ])

    await update.message.reply_text(
        "💎 Diamond tanlang:",
        reply_markup=keyboard
    )

# =========================
# BUY CALLBACK
# =========================

async def buy_callback(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    query = update.callback_query

    await query.answer("⚡ Loading...")

    user_id = query.from_user.id

    product = query.data.replace(
        "buy_",
        ""
    )

    user_data[user_id] = {
        "product": f"{product} 💎",
        "step": "uid"
    }

    await query.message.reply_text(
        f"""
🛒 <b>{product} 💎 tanlandi</b>

📩 UID va Server ID yuboring.

Misol:
12345678 (1234)
""",
        parse_mode="HTML"
    )

# =========================
# TEXT HANDLER
# =========================

async def text_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    user_id = update.effective_user.id

    text = update.message.text

    if user_id not in user_data:
        return

    if user_data[user_id]["step"] == "uid":

        user_data[user_id]["uid"] = text

        user_data[user_id]["step"] = "payment"

        await update.message.reply_text(
            f"""
💳 <b>To‘lov qiling</b>

💳 Karta:
<code>{CARD_NUMBER}</code>

📸 Screenshot yuboring.
""",
            parse_mode="HTML"
        )

# =========================
# PHOTO HANDLER
# =========================

async def photo_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    user = update.effective_user

    user_id = user.id

    if user_id not in user_data:
        return

    if user_data[user_id]["step"] != "payment":
        return

    order_id = random.randint(
        10000,
        99999
    )

    product = user_data[user_id]["product"]

    uid = user_data[user_id]["uid"]

    add_order(user_id)

    cursor.execute(
        """
        INSERT INTO orders

        VALUES (?, ?, ?, ?, ?)
        """,
        (
            order_id,
            user_id,
            product,
            uid,
            "Pending"
        )
    )

    db.commit()

    caption = f"""
🌑 <b>YANGI BUYURTMA</b>

🧾 Order ID:
<code>{order_id}</code>

👤 User:
@{user.username}

📦 Product:
{product}

📩 UID:
<code>{uid}</code>
"""

    keyboard = InlineKeyboardMarkup([
        [
            InlineKeyboardButton(
                "✅ Confirm",
                callback_data=f"confirm_{order_id}"
            ),

            InlineKeyboardButton(
                "❌ Reject",
                callback_data=f"reject_{order_id}"
            )
        ]
    ])

    await context.bot.send_photo(
        chat_id=ADMIN_ID,

        photo=update.message.photo[-1].file_id,

        caption=caption,

        parse_mode="HTML",

        reply_markup=keyboard
    )

    await update.message.reply_text(
        f"""
✅ Buyurtma yuborildi

🧾 Order ID:
<code>{order_id}</code>

⚡ Admin tez orada tekshiradi.
""",
        parse_mode="HTML"
    )

    del user_data[user_id]
