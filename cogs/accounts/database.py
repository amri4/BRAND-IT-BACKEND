from mycord import DB

db = DB()


def create_tables():

    db.create_table(
        "users",
        """
        google_id TEXT PRIMARY KEY,
        email TEXT NOT NULL,
        display_name TEXT NOT NULL,
        created_at TEXT NOT NULL
        """
    )

    db.create_table(
        "families",
        """
        family_id TEXT PRIMARY KEY,
        name TEXT NOT NULL,
        invite_code_hash TEXT NOT NULL UNIQUE,
        created_by TEXT NOT NULL,
        created_at TEXT NOT NULL
        """
    )

    db.create_table(
        "family_members",
        """
        google_id TEXT PRIMARY KEY,
        family_id TEXT NOT NULL,
        role TEXT NOT NULL,
        birth_date TEXT NOT NULL,
        joined_at TEXT NOT NULL
        """
    )