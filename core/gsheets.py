"""
Optional Google Sheets backend for persistent storage on hosts with an ephemeral filesystem
(like Streamlit Community Cloud, where data_store/ resets on sleep/redeploy).

Activated automatically when Streamlit secrets contain both `gcp_service_account` (a service
account key, as a TOML table) and `gsheets_spreadsheet_id`. When absent, every caller in this
app falls back to local JSON files instead - so local development needs no Google setup at all.

Storage model: each logical "table" (the user-accounts DB, the per-user progress DB) is kept as
a single JSON blob in one cell of its own worksheet. That's deliberately simple - fine for a
personal/small-team planner, but note there's no locking, so two writes at the exact same instant
could clobber each other. Good enough here; move to a real database if that ever matters.
"""

import json

import streamlit as st

try:
    import gspread
    from google.oauth2.service_account import Credentials
    _IMPORTS_OK = True
except ImportError:
    _IMPORTS_OK = False

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]


def is_configured() -> bool:
    if not _IMPORTS_OK:
        return False
    try:
        return "gcp_service_account" in st.secrets and "gsheets_spreadsheet_id" in st.secrets
    except Exception:
        return False


@st.cache_resource(show_spinner=False)
def _client():
    creds = Credentials.from_service_account_info(dict(st.secrets["gcp_service_account"]), scopes=SCOPES)
    return gspread.authorize(creds)


@st.cache_resource(show_spinner=False)
def _spreadsheet():
    return _client().open_by_key(st.secrets["gsheets_spreadsheet_id"])


def _get_or_create_worksheet(title: str):
    ss = _spreadsheet()
    try:
        return ss.worksheet(title)
    except gspread.WorksheetNotFound:
        ws = ss.add_worksheet(title=title, rows=10, cols=1)
        ws.update_acell("A1", "{}")
        return ws


def read_blob(sheet_title: str) -> dict:
    """Reads the whole JSON blob stored in cell A1 of the given worksheet."""
    ws = _get_or_create_worksheet(sheet_title)
    raw = ws.acell("A1").value
    if not raw:
        return {}
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        return {}


def write_blob(sheet_title: str, data: dict):
    ws = _get_or_create_worksheet(sheet_title)
    ws.update_acell("A1", json.dumps(data, default=str))
