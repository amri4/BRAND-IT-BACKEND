from werkzeug.security import generate_password_hash, check_password_hash
from .database import db

def register(first_name, last_name, email, password):
    if not first_name:
        return "Please enter your first name"
    elif not last name:
        return "Please enter your last name"
    elif not email:
        return "Please enter your email"
    elif not password:
        return "Please enter your password"
    hashed_password = generate_password_hash(password)
    email_exists = db.exists(
        "accounts",
        "email = ?",
        (email,)
    )
    if email_exists:
        return "This email is already registered"
    db.insert(
        "accounts",
        "first_name, last_name, email, password",
        (first_name, last_name, email, hashed_password)
    )
    return "success"