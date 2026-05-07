from telegram import (
    Update
)

from telegram.ext import (
    ContextTypes
)

from config import (
    ADMIN_ID
)

from database import (
    cursor,
    db
)

# =========================
# ADMIN CALLBACKS
# =========================

async def admin_callbacks(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    query = update.callback_query

    if query.from_user.id != ADMIN_ID:
        return

    # =========================
    # CONFIRM
    # =========================

    if query.data.startswith(
        "confirm_"
    ):

        order_id = query.data.replace(
            "confirm_",
            ""
        )

        cursor.execute(
            """
            UPDATE orders

            SET status='Confirmed'

            WHERE order_id=?
            """,
            (order_id,)
        )

        db.commit()

        await query.answer(
            "✅ Confirmed"
        )

        await query.edit_message_caption(
            caption=
            query.message.caption
            +
            "\n\n✅ CONFIRMED",

            parse_mode="HTML"
        )

    # =========================
    # REJECT
    # =========================

    elif query.data.startswith(
        "reject_"
    ):

        order_id = query.data.replace(
            "reject_",
            ""
        )

        cursor.execute(
            """
            UPDATE orders

            SET status='Rejected'

            WHERE order_id=?
            """,
            (order_id,)
        )

        db.commit()

        await query.answer(
            "❌ Rejected"
        )

        await query.edit_message_caption(
            caption=
            query.message.caption
            +
            "\n\n❌ REJECTED",

            parse_mode="HTML"
        )

# =========================
# ADMIN STATS
# =========================

async def admin_stats(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    if update.effective_user.id != ADMIN_ID:
        return

    cursor.execute(
        "SELECT COUNT(*) FROM users"
    )

    users = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM orders"
    )

    orders = cursor.fetchone()[0]

    text = f"""
👑 <b>Eclipse Admin Panel</b>

👥 Users:
{users}

📦 Orders:
{orders}
"""

    await update.message.reply_text(
        text,
        parse_mode="HTML"
    )

# =========================
# MAINTENANCE
# =========================

from config import (
    MAINTENANCE_MODE
)

maintenance = MAINTENANCE_MODE

async def maintenance_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE
):

    global maintenance

    if update.effective_user.id != ADMIN_ID:
        return

    if not context.args:

        await update.message.reply_text(
            """
⚙ Usage:

/maintenance on
/maintenance off
"""
        )

        return

    mode = context.args[0].lower()

    if mode == "on":

        maintenance = True

        await update.message.reply_text(
            "🛠 Maintenance ON"
        )

    elif mode == "off":

        maintenance = False

        await update.message.reply_text(
            "✅ Maintenance OFF"
        )
