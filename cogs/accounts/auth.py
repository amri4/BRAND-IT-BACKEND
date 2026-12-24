from werkzeug.security import generate_password_hash, check_password_hash

def register(first_name, last_name, email, pasword):
    hashed_password = generate_password_hash(password)
    return