"""
Shared PDF resource library. Any signed-in user can browse/download; only the admin role can
upload or delete (enforced here too, not just in the UI, so a future caller can't skip the check).
"""

import json
import os
import re
import uuid
from datetime import datetime, timezone

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# Lives under data/ (not data_store/) deliberately: data_store/ is gitignored runtime state,
# but these admin-curated PDFs are meant to be committed to the repo so they survive a redeploy
# (Streamlit Cloud resets any file not in the git repo on every restart/redeploy).
LIB_DIR = os.path.join(PROJECT_ROOT, "data", "pdf_library")
FILES_DIR = os.path.join(LIB_DIR, "files")
MANIFEST_PATH = os.path.join(LIB_DIR, "manifest.json")

MAX_SIZE_BYTES = 25 * 1024 * 1024


def _ensure_dirs():
    os.makedirs(FILES_DIR, exist_ok=True)


def _load_manifest() -> list:
    _ensure_dirs()
    if not os.path.exists(MANIFEST_PATH):
        return []
    try:
        with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return []


def _save_manifest(entries: list):
    _ensure_dirs()
    with open(MANIFEST_PATH, "w", encoding="utf-8") as f:
        json.dump(entries, f, indent=2)


def _clean_display_name(name: str) -> str:
    base = os.path.basename(name or "document.pdf")
    base = re.sub(r"[\r\n\t]", " ", base).strip()
    return base[:150] or "document.pdf"


def list_pdfs(domain: str = None) -> list:
    entries = _load_manifest()
    if domain:
        entries = [e for e in entries if e["domain"] == domain]
    return sorted(entries, key=lambda e: e["uploaded_at"], reverse=True)


def upload_pdf(file_bytes: bytes, original_name: str, domain: str, uploaded_by: str,
               requester_is_admin: bool, allowed_domains: list):
    """Returns (ok: bool, message: str)."""
    if not requester_is_admin:
        return False, "Only the admin account can upload resources."
    if domain not in allowed_domains:
        return False, "Unrecognized domain area."
    if not file_bytes:
        return False, "The uploaded file is empty."
    if len(file_bytes) > MAX_SIZE_BYTES:
        return False, f"File too large - max {MAX_SIZE_BYTES // (1024*1024)} MB."
    if file_bytes[:4] != b"%PDF":
        return False, "That doesn't look like a valid PDF file."

    _ensure_dirs()
    entry_id = uuid.uuid4().hex
    stored_name = f"{entry_id}.pdf"
    with open(os.path.join(FILES_DIR, stored_name), "wb") as f:
        f.write(file_bytes)

    entries = _load_manifest()
    entries.append({
        "id": entry_id,
        "stored_name": stored_name,
        "original_name": _clean_display_name(original_name),
        "domain": domain,
        "uploaded_by": uploaded_by,
        "uploaded_at": datetime.now(timezone.utc).isoformat(),
        "size": len(file_bytes),
    })
    _save_manifest(entries)
    return True, "Uploaded successfully."


def get_file_path(entry_id: str):
    for e in _load_manifest():
        if e["id"] == entry_id:
            path = os.path.join(FILES_DIR, e["stored_name"])
            if os.path.exists(path):
                return path
    return None


def delete_pdf(entry_id: str, requester_is_admin: bool):
    if not requester_is_admin:
        return False, "Only the admin account can delete resources."
    entries = _load_manifest()
    remaining = [e for e in entries if e["id"] != entry_id]
    target = next((e for e in entries if e["id"] == entry_id), None)
    if not target:
        return False, "Resource not found."
    path = os.path.join(FILES_DIR, target["stored_name"])
    if os.path.exists(path):
        os.remove(path)
    _save_manifest(remaining)
    return True, "Deleted."
