# Interview Prep Planner

A personalized interview-prep planner covering QA Automation (Junior → Architect), Java Developer,
Python Developer, Data Scientist, DevOps Engineer, Scrum Master, and Product Manager. Every role's
plan also rotates in the four tracks every candidate gets asked about: Cloud, Kubernetes, CI/CD,
and Databases.

**Author:** Bhimashankar Teli · bteli.selenium@gmail.com · +91 9632419419

## Run locally

```
pip install -r requirements.txt
streamlit run app.py
```

## Accounts

Every visitor signs in or creates their own account (username + password, hashed with PBKDF2 —
nothing stored in plaintext). Each account gets its own private plan and progress. A seeded admin
account (`admin` / `admin`) is created automatically on first run — change its password by
registering a new admin manually if you deploy this beyond personal use, since that default is
intentionally weak.

By default this is stored in local JSON files under `data_store/` — fine for local use, but on
Streamlit Community Cloud that storage resets whenever the app sleeps or redeploys, so a user who
comes back later would find their account/progress gone. See **Persistent storage** below to fix
that for a real deployment.

## Persistent storage (Google Sheets)

So accounts and progress survive restarts/redeploys on Streamlit Cloud, the app can store them in
a Google Sheet instead of local files. This is **optional and auto-detected** — with no secrets
configured, everything falls back to local JSON files exactly as before (nothing to set up for
local development).

Setup (one time):

1. In [Google Cloud Console](https://console.cloud.google.com/), create/pick a project and enable
   the **Google Sheets API**.
2. Create a **Service Account**, then create and download a JSON key for it.
3. Create a new Google Sheet (any name/content — the app creates its own tabs automatically), and
   **share it** with the service account's email (found in the key as `client_email`), giving it
   **Editor** access.
4. Copy the spreadsheet ID from its URL: `https://docs.google.com/spreadsheets/d/<THIS_PART>/edit`.
5. Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml` (local dev) — or paste the
   same content into your Streamlit Cloud app's **Settings → Secrets** (deployed) — and fill in the
   spreadsheet ID plus every field from the downloaded JSON key.

Once that secret is present, the app automatically switches to Google Sheets for both accounts and
per-user progress (two tabs, `users_db` and `progress_db`, created on first write). The sidebar
shows which backend is active (☁️ Google Sheets vs. 💾 local file) so you can confirm it took
effect. `.streamlit/secrets.toml` is gitignored — never commit your real credentials.

## How it works

1. **Home (`app.py`)** — pick your designation, target level, whether you're a working professional
   (study windows: 06:00–10:00 and 19:00–22:00 on weekdays, full days on weekends) or fully available
   (06:00–22:00 every day), a start date, and plan length. Also surfaces alerts: overdue sessions,
   today's due revisions, and your current day-streak.
2. **Study Plan** — the generated day-by-day timetable: core topics, hands-on practice, the rotating
   common tracks (now including GenAI/LLM/RAG alongside Cloud/Kubernetes/CI-CD/Databases), mock-
   interview Q&A (with architecture diagrams where relevant), a weekly case study, and spaced-
   repetition revision slots (topics resurface at +3/+7/+14 days). Checkboxes persist per account.
   Every core/common session has a "Topic notes (Basic / Moderate)" expander with short written
   notes — covering every role/level, not just QA (`data/topic_content.py`).
3. **Interview Prep** — browse/search the full question bank by role, category (API Testing, UI
   Testing, Design Patterns, Playwright, Playwright Agents, etc.), or common track, with a
   "quiz me" random-question mode. Architecture-heavy answers render a Mermaid diagram.
4. **Case Studies** — scenario-based practice with discussion prompts, trackable as practiced.
5. **Progress** — overall completion, breakdown by session type, overdue alerts, streak, and today's
   checklist.
6. **Resource Library** — admin-only PDF uploads tagged by domain area (role or "General"); every
   signed-in user can browse and download them.

## Project layout

```
app.py                  Home / profile setup / alerts
pages/                   Streamlit multipage app (Study Plan, Interview Prep, Case Studies,
                         Progress, Resource Library)
core/auth.py             Account registration & login (PBKDF2-hashed passwords)
core/gsheets.py          Optional Google Sheets backend (auto-detected via secrets)
core/scheduler.py        Timetable generation, topic rotation, spaced revision, overdue/streak alerts
core/storage.py          Per-user progress persistence (Google Sheets, or local JSON fallback)
core/library.py          Admin-gated PDF resource library (data/pdf_library/ - committed to git)
data/roles.py            Curriculum per role & level
data/common_topics.py    Cloud / Kubernetes / CI-CD / Database / GenAI-LLM-RAG tracks
data/questions.py        Interview question bank (+ Mermaid architecture diagrams)
data/case_studies.py     Scenario-based case studies per role
data/pdf_library/        Uploaded PDFs + manifest.json (created on first admin upload)
ui/style.py              Shared CSS + Mermaid renderer
ui/auth_widgets.py       Login/signup gate + sidebar account badge
```

## Adding a new role later

Add an entry to `ROLES` in `data/roles.py` (icon, levels, topics, weeks_hint, focus), then optionally
add entries to `INTERVIEW_QUESTIONS` and `CASE_STUDIES` keyed by the same role name. No other code
changes are needed — every page reads from `ROLE_NAMES` dynamically.

## Deploying to Streamlit Community Cloud

Push this folder to a GitHub repo and point Streamlit Cloud at `app.py`. Two different persistence
behaviors to know about:

- **`data_store/`** (accounts, per-user progress) is gitignored and ephemeral on most free
  hosting — it resets on redeploy/restart, *unless* you set up the Google Sheets backend above,
  in which case this is bypassed entirely and accounts/progress live in the Sheet instead.
- **`data/pdf_library/`** (admin-uploaded PDFs + their manifest) is **not** gitignored on purpose.
  Streamlit Cloud rebuilds the app from whatever is in your GitHub repo, so a PDF uploaded through
  the running app only lives on that container's disk until the next restart/redeploy - it will
  look like it "disappeared." To make an upload permanent, after uploading via the admin account,
  commit and push the new files it created:
  ```
  git add data/pdf_library
  git commit -m "Add resource: <name>"
  git push
  ```
  Then redeploy (or it'll pick up the new commit automatically if auto-deploy is on). Uploads stay
  under the 25 MB per-file limit enforced in `core/library.py`, comfortably under GitHub's 100 MB
  hard limit per file.
