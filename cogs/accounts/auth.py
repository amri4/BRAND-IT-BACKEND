
from google.oauth2 import id_token
from google.auth.transport import requests


GOOGLE_CLIENT_ID = "3806002998-v2idmk9sok0futk7b18gm0sn2mi09eoh.apps.googleusercontent.com"


def verify_google_token(token):

    try:
        user = id_token.verify_oauth2_token(
            token,
            requests.Request(),
            GOOGLE_CLIENT_ID
        )

        return {
            "google_id": user["sub"],
            "email": user["email"],
            "display_name": user.get("name", ""),
            "email_verified": user.get("email_verified", False)
        }

    except (ValueError, KeyError):
        return None
