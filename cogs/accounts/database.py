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
        password TEXT NOT NULL,
        is_verified INTEGER DEFAULT 0,
        verification_code TEXT,
        code_expires INTEGER
        """
    )