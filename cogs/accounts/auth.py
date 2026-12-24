from werkzeug.security import generate_password_hash, check_password_hash
from .database import db

def register(first_name, last_name, email, pasword):
    hashed_password = generate_password_hash(password)
    db.insert(
        "accouunts",
        "first_name, last_name, email, password",
        (first_name, last_name, email, hashed_password)
    )
    return