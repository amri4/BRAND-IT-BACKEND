from google.oauth2 import id_token
from google.auth.transport import requests

GOOGLE_CLIENT_ID = "YOUR_GOOGLE_CLIENT_ID"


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
            "display_name": user.get("name", "")
        }

    except ValueError:
        return None