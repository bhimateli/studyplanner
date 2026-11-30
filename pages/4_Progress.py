from datetime import date

import streamlit as st

from core import storage
from core.scheduler import generate_plan, flatten_sessions, compute_alerts
from data.roles import ROLES
from data.case_studies import CASE_STUDIES
from ui.style import inject_base_css, KIND_ICONS
from ui.auth_widgets import require_login, sidebar_user_badge

st.set_page_config(page_title="Progress", page_icon="📊", layout="wide")
inject_base_css()

user = require_login()
sidebar_user_badge(user)
username = user["username"]

profile = storage.get_profile(username)
if not profile:
    st.warning("No profile yet.")
    st.page_link("app.py", label="⬅️ Go set up your profile", icon="🧭")
    st.stop()

role = profile["role"]
level = profile["level"]
icon = ROLES[role]["icon"]

st.title("📊 Progress Dashboard")
st.caption(f"{icon} **{role}** → **{level}** · {profile['plan_weeks']}-week plan starting {profile['start_date'].strftime('%d %b %Y')}")


@st.cache_data(show_spinner=False)
def _build_plan(role, level, status, start_date, weeks):
    return generate_plan(role, level, status, start_date, weeks)


plan = _build_plan(role, level, profile["employment_status"], profile["start_date"], profile["plan_weeks"])
flat = flatten_sessions(plan)
completed = storage.get_completed_sessions(username)

alerts = compute_alerts(flat, completed, date.today())
if alerts["overdue_count"] > 0:
    with st.expander(f"⏰ {alerts['overdue_count']} overdue session(s) - click to see a few", expanded=False):
        for s in alerts["overdue_sample"]:
            st.markdown(f"- {s['date'].strftime('%d %b')} · {s.get('title','')}")
if alerts["streak_days"] >= 2:
    st.success(f"🔥 {alerts['streak_days']}-day streak", icon="🔥")

total = len(flat)
done = sum(1 for s in flat if s["id"] in completed)

m1, m2, m3 = st.columns(3)
m1.metric("Sessions completed", f"{done} / {total}")
m2.metric("Overall completion", f"{(done/total*100):.0f}%" if total else "0%")

cases = CASE_STUDIES.get(role, [])
case_done = len(storage.get_completed_case_studies(username))
m3.metric("Case studies practiced", f"{min(case_done, len(cases))} / {len(cases)}" if cases else "0 / 0")

st.progress(done / total if total else 0)

st.divider()
st.subheader("Completion by session type")

by_kind = {}
for s in flat:
    by_kind.setdefault(s["kind_label"], [0, 0])
    by_kind[s["kind_label"]][1] += 1
    if s["id"] in completed:
        by_kind[s["kind_label"]][0] += 1

chart_data = {label: vals[0] for label, vals in by_kind.items()}
st.bar_chart(chart_data)

for label, (d, t) in by_kind.items():
    st.write(f"{label}: {d}/{t} done")

st.divider()
st.subheader("📍 Today")

today = date.today()
today_entries = [day for week in plan for day in week["days"] if day["date"] == today]
if today_entries:
    day = today_entries[0]
    today_ids = [s["id"] for s in day["sessions"]]
    today_done = sum(1 for sid in today_ids if sid in completed)
    st.write(f"{today_done}/{len(today_ids)} of today's sessions are complete.")
    for s in day["sessions"]:
        mark = "✅" if s["id"] in completed else "⬜"
        st.markdown(f"{mark} {KIND_ICONS.get(s['kind'],'')} **{s['time']}** — {s.get('title','')}")
    st.page_link("pages/1_Study_Plan.py", label="Open today in Study Plan", icon="📅")
else:
    st.info("Today's date falls outside your current plan range.")

st.divider()
with st.expander("⚠️ Reset all progress"):
    st.write("This clears every completed-session and completed-case-study checkbox. Your profile/plan settings are kept.")
    confirm = st.checkbox("Yes, I'm sure - reset my progress")
    if st.button("Reset progress", disabled=not confirm):
        storage.reset_progress(username)
        st.success("Progress reset.")
        st.rerun()
