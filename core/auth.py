"""
Local username/password accounts. Passwords are salted + hashed (PBKDF2-SHA256), never stored
in plaintext. Storage is a JSON blob - kept in Google Sheets when configured (see core/gsheets.py,
needed for persistence on ephemeral hosts like Streamlit Cloud), otherwise a local JSON file.
Not a substitute for a real auth provider in a large/public deployment.
"""

import hashlib
import json
import os
import re
import secrets
from datetime import datetime, timezone

from core import gsheets

STORE_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data_store")
USERS_PATH = os.path.join(STORE_DIR, "users.json")
SHEET_TITLE = "users_db"

USERNAME_RE = re.compile(r"^[a-zA-Z0-9_.-]{3,32}$")
MIN_PASSWORD_LEN = 4

SEED_ADMIN_USERNAME = "admin"
SEED_ADMIN_PASSWORD = "admin"


def _ensure_dir():
    os.makedirs(STORE_DIR, exist_ok=True)


def _hash_password(password: str, salt: str) -> str:
    return hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 100_000).hex()


def _load() -> dict:
    if gsheets.is_configured():
        data = gsheets.read_blob(SHEET_TITLE)
        if "users" not in data:
            data["users"] = {}
        return data

    _ensure_dir()
    if not os.path.exists(USERS_PATH):
        return {"users": {}}
    try:
        with open(USERS_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
        if "users" not in data:
            data["users"] = {}
        return data
    except (json.JSONDecodeError, OSError):
        return {"users": {}}


def _save(data: dict):
    if gsheets.is_configured():
        gsheets.write_blob(SHEET_TITLE, data)
        return

    _ensure_dir()
    with open(USERS_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def safe_username_key(username: str) -> str:
    """Filesystem-safe folder key for a username's private progress data."""
    key = re.sub(r"[^a-zA-Z0-9_.-]", "_", username.strip().lower())
    return key or "user"


def ensure_seed_admin():
    data = _load()
    key = SEED_ADMIN_USERNAME.lower()
    if key not in data["users"]:
        salt = secrets.token_hex(16)
        data["users"][key] = {
            "username": SEED_ADMIN_USERNAME,
            "salt": salt,
            "password_hash": _hash_password(SEED_ADMIN_PASSWORD, salt),
            "role": "admin",
            "created_at": datetime.now(timezone.utc).isoformat(),
        }
        _save(data)


def register(username: str, password: str):
    """Returns (ok: bool, message: str)."""
    username = (username or "").strip()
    if not USERNAME_RE.match(username):
        return False, "Username must be 3-32 characters: letters, numbers, '.', '_' or '-' only."
    if len(password or "") < MIN_PASSWORD_LEN:
        return False, f"Password must be at least {MIN_PASSWORD_LEN} characters."

    data = _load()
    key = username.lower()
    if key in data["users"]:
        return False, "That username is already taken."

    salt = secrets.token_hex(16)
    data["users"][key] = {
        "username": username,
        "salt": salt,
        "password_hash": _hash_password(password, salt),
        "role": "user",
        "created_at": datetime.now(timezone.utc).isoformat(),
    }
    _save(data)
    return True, "Account created."


def authenticate(username: str, password: str):
    """Returns {'username':..., 'role':...} on success, else None."""
    ensure_seed_admin()
    data = _load()
    key = (username or "").strip().lower()
    record = data["users"].get(key)
    if not record:
        return None
    if _hash_password(password or "", record["salt"]) != record["password_hash"]:
        return None
    return {"username": record["username"], "role": record["role"]}
