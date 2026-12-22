from cogs.accounts.database import db
from datetime import datetime, timezone
import secrets
import hashlib
import uuid

def get_user(google_id):
    return db.fetchone(
        "users",
        "google_id = ?",
        (google_id,)
    )

def create_user(google_id, email, display_name):

    created_at = datetime.now(timezone.utc).isoformat()

    db.insert(
        "users",
        "google_id, email, display_name, created_at",
        (google_id, email, display_name, created_at)
    )

def get_membership(google_id):
    return db.fetchone(
        "family_members",
        "google_id = ?",
        (google_id,)
    )

def get_family(family_id):
    return db.fetchone(
        "families",
        "family_id = ?",
        (family_id,)
    )

def generate_invite_code():

    code = secrets.token_urlsafe(9)

    code_hash = hashlib.sha256(
        code.encode()
    ).hexdigest()

    return code, code_hash