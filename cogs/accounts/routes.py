from flask import Blueprint, request, jsonify, session

from .auth import verify_google_token
from .accounts import (get_user, create_user, get_membership)

accounts = Blueprint("accounts", __name__)