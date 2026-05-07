from telegram import (
    Update
)

from telegram.ext import (
    ContextTypes
)

from database import (
    get_balance,
    get_orders,
    cursor
)

# =========================
# PROFILE
# =========================

async def profile_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    user = update.effective_user

    balance = get_balance(user.id)

    orders = get_orders(user.id)

    text = f"""
👤 <b>User Profile</b>

🆔 ID:
<code>{user.id}</code>

👤 Username:
@{user.username}

📦 Orders:
{orders}

💰 Balance:
{balance} so'm
"""

    await update.message.reply_text(
        text,
        parse_mode="HTML"
    )

# =========================
# HISTORY
# =========================

async def history_handler(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    user_id = update.effective_user.id

    cursor.execute(
        """
        SELECT order_id,
        product,
        status

        FROM orders

        WHERE user_id=?

        ORDER BY order_id DESC

        LIMIT 5
        """,
        (user_id,)
    )

    orders = cursor.fetchall()

    if not orders:

        await update.message.reply_text(
            "📭 History bo‘sh."
        )

        return

    text = "📜 <b>Order History</b>\n\n"

    for order in orders:

        text += (
            f"🧾 #{order[0]}\n"
            f"📦 {order[1]}\n"
            f"📌 {order[2]}\n\n"
        )

    await update.message.reply_text(
        text,
        parse_mode="HTML"
    )
