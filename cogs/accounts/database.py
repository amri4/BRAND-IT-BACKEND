import mycord

db = mycord.DB()

def create_tables():
    db.create_table(
        "accounts",
        """
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL
        """
    )
    db.create_table(
        "pending_accounts",
        """
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        first_name TEXT NOT NULL,
        last_name TEXT NOT NULL,
        email TEXT UNIQUE NOT NULL,
        password TEXT NOT NULL,
        verification_code TEXT,
        code_expires INTEGER,
        registration_token TEXT UNIQUE NOT NULL
        """
    )