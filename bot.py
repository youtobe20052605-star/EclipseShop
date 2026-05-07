from telegram.ext import (
    Application,
    CommandHandler,
    MessageHandler,
    CallbackQueryHandler,
    filters
)

from config import TOKEN

from handlers.start import (
    start
)

from handlers.profile import (
    profile_handler,
    history_handler
)

from handlers.orders import (
    diamond_menu,
    buy_callback,
    text_handler,
    photo_handler
)

from handlers.admin import (
    admin_callbacks,
    admin_stats,
    maintenance_command
)

# =========================
# MAIN
# =========================

def main():

    app = (
        Application.builder()
        .token(TOKEN)
        .build()
    )

    # =========================
    # START
    # =========================

    app.add_handler(
        CommandHandler(
            "start",
            start
        )
    )

    # =========================
    # PROFILE
    # =========================

    app.add_handler(
        MessageHandler(
            filters.Regex("^👤 Profil$"),
            profile_handler
        )
    )

    app.add_handler(
        MessageHandler(
            filters.Regex("^📜 History$"),
            history_handler
        )
    )

    # =========================
    # DIAMOND
    # =========================

    app.add_handler(
        MessageHandler(
            filters.Regex("^💎 Olmos$"),
            diamond_menu
        )
    )

    # =========================
    # TEXT
    # =========================

    app.add_handler(
        MessageHandler(
            filters.TEXT
            &
            ~filters.COMMAND,
            text_handler
        )
    )

    # =========================
    # PHOTO
    # =========================

    app.add_handler(
        MessageHandler(
            filters.PHOTO,
            photo_handler
        )
    )

    # =========================
    # BUY CALLBACK
    # =========================

    app.add_handler(
        CallbackQueryHandler(
            buy_callback,
            pattern="^buy_"
        )
    )

    # =========================
    # ADMIN CALLBACK
    # =========================

    app.add_handler(
        CallbackQueryHandler(
            admin_callbacks,
            pattern="^(confirm_|reject_)"
        )
    )

    # =========================
    # ADMIN PANEL
    # =========================

    app.add_handler(
        CommandHandler(
            "maintenance",
            maintenance_command
        )
    )

    print(
        "🌑 Eclipse Shop V22 ishladi!"
    )

    app.run_polling()

# =========================
# RUN
# =========================

if __name__ == "__main__":
    main()
