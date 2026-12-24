from werkzeug.security import generate_password_hash, check_password_hash
from .database import db

def register(first_name, last_name, email, password):
    hashed_password = generate_password_hash(password)
    db.insert(
        "accounts",
        "first_name, last_name, email, password",
        (first_name, last_name, email, hashed_password)
    )
    return "success"