import re
import secrets
import time
from werkzeug.security import generate_password_hash, check_password_hash
from .database import db
from .mailer import send_verification_email


def register(first_name, last_name, email, password):

    registration_token = secrets.token_urlsafe(32)

    if not first_name:
        return {
            "status": "error",
            "field": "first_name",
            "message": "Please enter your first name"
        }
    elif not last_name:
        return {
            "status": "error",
            "field": "last_name",
            "message": "Please enter your last name"
        }
    elif not email:
        return {
            "status": "error",
            "field": "email",
            "message": "Please enter your email"
        }
    elif not password:
        return {
            "status": "error",
            "field": "password",
            "message": "Please enter your password"
        }
   
    email_form = "^[a-z0-9._%+-]+@[a-z0-9]+\.[a-z]+$"

    if not re.fullmatch(email_form, email):
        return {
            "status": "error",
            "field": "email",
            "message": "Invalid email account"
        }

    hashed_password = generate_password_hash(password)
    
    email_exists = db.exists(
        "accounts",
        "email = ?",
        (email,)
    )
    pending_exists = db.exists(
        "pending_accounts",
        "email = ?",
        (email,)
    )
    if email_exists or pending_exists:
        return {
            "status": "error",
            "field": "email",
            "message": "This email is already registered"
        }
        
    verification_code = secrets.randbelow(900000) + 100000
    code_expires = time.time() + 600
    hashed_code = generate_password_hash(str(verification_code))
    
    db.insert(
        "pending_accounts",
        """
        first_name,
        last_name,
        email,
        password,
        verification_code,
        code_expires,
        registration_token
        """,
        (
            first_name,
            last_name,
            email,
            hashed_password,
            hashed_code,
            code_expires,
            registration_token
        )
    )
    ver_email = send_verification_email(email, first_name, last_name, verification_code)

    if not ver_email:
        db.delete(
            "pending_accounts",
            "email = ?",
            (email,)
        )
        return {
            "status": "error",
            "field": "general",
            "message": "An error occured while sending the OTP Code"
        }
    
    return {
        "status": "pending_verification",
        "registration_token": registration_token,
        "message": "Verification code sent successfully"
    }



def verify_email(registration_token, code):

    pending = db.fetchone(
        "pending_accounts",
        "registration_token = ?",
        (registration_token,)
    )
    if pending is None:
        return {
            "status": "error",
            "field": "email",
            "message": "Account not found"
        }
    if time.time() > pending[6]:
        return {
            "status": "error",
            "field": "code",
            "message": "Verification code expired"
        }

    code_valid = check_password_hash(pending[5], str(code))

    if not code_valid:
        return {
            "status": "error",
            "field": "code",
            "message": "Invalid verification code"
        }
    db.insert(
        "accounts",
        "first_name, last_name, email, password",
        (pending[1], pending[2], pending[3], pending[4])
    )
    db.delete(
        "pending_accounts",
        "registration_token = ?",
        (registration_token,)
    )
    return {
        "status": "registered",
        "message": "Email verified successfully"
    }



def resend_verification_code(registration_token):
    pending = db.fetchone(
        "pending_accounts",
        "registration_token = ?",
        (registration_token,)
    )
    if pending is None:
        return {
            "status": "error",
            "field": "general",
            "message": "Registration not found"
        }
    verification_code = secrets.randbelow(900000) + 100000
    code_expires = time.time() + 600
    hashed_code = generate_password_hash(str(verification_code))

    db.update(
        "pending_accounts",
        "verification_code, code_expires",
        "registration_token = ?",
        (verification_code, code_expires, registration_token)
    )
    ver_email = send_verification_email(pending[3], pending[1], pending[2], verification_code)

    if not ver_email:
        return {
            "status": "error",
            "message": "An error occured while sending the code"
        }
    return {
        "status": "success",
        "message": "A new verification code has been sent"
    }



def login(email, password):
    
    account = db.fetchone(
        "accounts",
        "email = ?",
        (email,)
    )
    pending = db.fetchone(
        "pending_accounts",
        "email = ?",
        (email,)
    )
    if pending:
        return {
            "status": "error",
            "field": "email",
            "message": "This email isn't verified"
        }
    if account is None:
        return {
            "status": "error",
            "field": "general",
            "message": "Invalid email or password"
        }
    password_valid = check_password_hash(account[4], password)

    if not password_valid:
        return {
            "status": "error",
            "field": "general",
            "message": "Invalid email or password"
        }

    return {
        "id": account[0],
        "first_name": account[1],
        "last_name": account[2],
        "email": account[3],
        "status": "logged_in",
        "message": "Logged in successfully"
    }