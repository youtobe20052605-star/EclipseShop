import sqlite3

db = sqlite3.connect(
    "eclipse_shop.db",
    check_same_thread=False
)

cursor = db.cursor()

# =========================
# USERS
# =========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS users (

    user_id INTEGER PRIMARY KEY,

    username TEXT,

    balance INTEGER DEFAULT 0,

    orders INTEGER DEFAULT 0
)
""")

# =========================
# ORDERS
# =========================

cursor.execute("""
CREATE TABLE IF NOT EXISTS orders (

    order_id INTEGER PRIMARY KEY,

    user_id INTEGER,

    product TEXT,

    uid TEXT,

    status TEXT
)
""")

db.commit()

# =========================
# SAVE USER
# =========================

def save_user(user_id, username):

    cursor.execute(
        """
        INSERT OR IGNORE INTO users
        (user_id, username)

        VALUES (?, ?)
        """,
        (
            user_id,
            username
        )
    )

    db.commit()

# =========================
# GET BALANCE
# =========================

def get_balance(user_id):

    cursor.execute(
        """
        SELECT balance
        FROM users
        WHERE user_id=?
        """,
        (user_id,)
    )

    result = cursor.fetchone()

    if result:
        return result[0]

    return 0

# =========================
# ADD ORDER
# =========================

def add_order(user_id):

    cursor.execute(
        """
        UPDATE users
        SET orders = orders + 1
        WHERE user_id=?
        """,
        (user_id,)
    )

    db.commit()

# =========================
# GET ORDERS
# =========================

def get_orders(user_id):

    cursor.execute(
        """
        SELECT orders
        FROM users
        WHERE user_id=?
        """,
        (user_id,)
    )

    result = cursor.fetchone()

    if result:
        return result[0]

    return 0
