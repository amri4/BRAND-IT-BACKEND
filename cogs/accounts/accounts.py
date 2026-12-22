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

def create_family(name, google_id, birth_date, relationship):

    family_id = uuid.uuid4().hex

    invite_code, invite_code_hash = generate_invite_code()

    created_at = datetime.now(timezone.utc).isoformat()
    joined_at = created_at

    db.insert(
        "families",
        "family_id, name, invite_code_hash, created_by, created_at",
        (
            family_id,
            name,
            invite_code_hash,
            google_id,
            created_at
        )
    )

    try:
        db.insert(
            "family_members",
            "google_id, family_id, role, birth_date, joined_at",
            (
                google_id,
                family_id,
                relationship,
                birth_date,
                joined_at
            )
        )

    except Exception:
        db.delete(
            "families",
            "family_id = ?",
            (family_id,)
        )
        raise

    return family_id, invite_code