"""
Persistence for each user's plan and progress, so they survive across Streamlit reruns/restarts
and across logging back in later. Every function takes a `username`. Backed by Google Sheets
when configured (see core/gsheets.py - needed on ephemeral hosts like Streamlit Cloud), otherwise
a local JSON file per user under data_store/users/<safe_key>/progress.json.
"""

import json
import os
from datetime import date

from core import gsheets
from core.auth import safe_username_key

STORE_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data_store")
USERS_DIR = os.path.join(STORE_DIR, "users")
SHEET_TITLE = "progress_db"

DEFAULT_STORE = {
    "profile": None,
    "completed_sessions": [],
    "completed_case_studies": [],
}


def _user_dir(username: str) -> str:
    d = os.path.join(USERS_DIR, safe_username_key(username))
    os.makedirs(d, exist_ok=True)
    return d


def _store_path(username: str) -> str:
    return os.path.join(_user_dir(username), "progress.json")


def load(username: str) -> dict:
    if gsheets.is_configured():
        all_users = gsheets.read_blob(SHEET_TITLE)
        user_data = all_users.get(safe_username_key(username))
        merged = dict(DEFAULT_STORE)
        if user_data:
            merged.update(user_data)
        return merged

    path = _store_path(username)
    if not os.path.exists(path):
        return dict(DEFAULT_STORE)
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
        merged = dict(DEFAULT_STORE)
        merged.update(data)
        return merged
    except (json.JSONDecodeError, OSError):
        return dict(DEFAULT_STORE)


def save(username: str, data: dict):
    if gsheets.is_configured():
        all_users = gsheets.read_blob(SHEET_TITLE)
        all_users[safe_username_key(username)] = data
        gsheets.write_blob(SHEET_TITLE, all_users)
        return

    path = _store_path(username)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, default=str)


def get_profile(username: str):
    store = load(username)
    profile = store.get("profile")
    if profile and isinstance(profile.get("start_date"), str):
        profile["start_date"] = date.fromisoformat(profile["start_date"])
    return profile


def set_profile(username: str, role: str, level: str, employment_status: str, start_date: date, plan_weeks: int):
    store = load(username)
    store["profile"] = {
        "role": role,
        "level": level,
        "employment_status": employment_status,
        "start_date": start_date.isoformat(),
        "plan_weeks": plan_weeks,
    }
    save(username, store)


def toggle_session(username: str, session_id: str, completed: bool):
    store = load(username)
    done = set(store.get("completed_sessions", []))
    if completed:
        done.add(session_id)
    else:
        done.discard(session_id)
    store["completed_sessions"] = list(done)
    save(username, store)


def get_completed_sessions(username: str) -> set:
    store = load(username)
    return set(store.get("completed_sessions", []))


def toggle_case_study(username: str, case_key: str, completed: bool):
    store = load(username)
    done = set(store.get("completed_case_studies", []))
    if completed:
        done.add(case_key)
    else:
        done.discard(case_key)
    store["completed_case_studies"] = list(done)
    save(username, store)


def get_completed_case_studies(username: str) -> set:
    store = load(username)
    return set(store.get("completed_case_studies", []))


def reset_progress(username: str):
    store = load(username)
    store["completed_sessions"] = []
    store["completed_case_studies"] = []
    save(username, store)
