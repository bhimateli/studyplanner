import streamlit as st

from core import storage
from core.scheduler import generate_plan, flatten_sessions
from data.roles import ROLES
from ui.style import inject_base_css, kind_pill, render_mermaid
from ui.auth_widgets import require_login, sidebar_user_badge

st.set_page_config(page_title="Study Plan", page_icon="📅", layout="wide")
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

st.title("📅 Your Study Plan")
st.caption(
    f"{icon} **{role}** → target level **{level}** · "
    f"{'💼 Working-professional schedule' if profile['employment_status'] == 'working' else '🕊️ Full-availability schedule'} · "
    f"Starts {profile['start_date'].strftime('%A, %d %b %Y')} · {profile['plan_weeks']} weeks"
)


@st.cache_data(show_spinner=False)
def _build_plan(role, level, status, start_date, weeks):
    return generate_plan(role, level, status, start_date, weeks)


plan = _build_plan(role, level, profile["employment_status"], profile["start_date"], profile["plan_weeks"])
flat = flatten_sessions(plan)
completed = storage.get_completed_sessions(username)

overall_done = sum(1 for s in flat if s["id"] in completed)
st.progress(overall_done / len(flat) if flat else 0,
            text=f"Overall progress: {overall_done}/{len(flat)} sessions complete")

st.divider()

week_options = [w["week_num"] for w in plan]
selected_week = st.selectbox("Jump to week", week_options, format_func=lambda w: f"Week {w}")
week_data = next(w for w in plan if w["week_num"] == selected_week)

day_labels = [f"{d['weekday_name'][:3]} {d['date'].strftime('%d %b')}" for d in week_data["days"]]
day_tabs = st.tabs(day_labels)

for tab, day in zip(day_tabs, week_data["days"]):
    with tab:
        day_session_ids = [s["id"] for s in day["sessions"]]
        day_done = sum(1 for sid in day_session_ids if sid in completed)
        st.caption(f"{day_done}/{len(day_session_ids)} sessions done today")

        for session in day["sessions"]:
            sid = session["id"]
            is_done = sid in completed
            card_class = "planner-card done" if is_done else "planner-card"

            header_html = (
                f'<div class="{card_class}">'
                f'<span class="time-chip">{session["time"]}</span> '
                f'{kind_pill(session["kind"], session["kind_label"])}'
                f'<div style="margin-top:0.5rem;font-size:1.02rem;font-weight:600;">{session.get("title","")}</div>'
            )
            if session.get("subtitle"):
                header_html += f'<div style="color:#6B7280;font-size:0.88rem;">{session["subtitle"]}</div>'
            header_html += "</div>"
            st.markdown(header_html, unsafe_allow_html=True)

            inner_cols = st.columns([0.12, 0.88])
            with inner_cols[0]:
                new_val = st.checkbox("Done", value=is_done, key=f"chk_{sid}")
                if new_val != is_done:
                    storage.toggle_session(username, sid, new_val)
                    st.rerun()

            with inner_cols[1]:
                if session["kind"] in ("CORE", "COMMON") and session.get("content"):
                    with st.expander("📘 Topic notes (Basic / Moderate)", expanded=False):
                        st.markdown("**Basic**")
                        st.markdown(session["content"]["basic"])
                        st.markdown("**Moderate**")
                        st.markdown(session["content"]["moderate"])

                if session["kind"] == "MOCK" and session.get("answer"):
                    with st.expander("Show model answer"):
                        st.markdown(session["answer"])
                        if session.get("diagram"):
                            render_mermaid(session["diagram"])

                elif session["kind"] == "CASE_STUDY" and session.get("scenario"):
                    with st.expander("Open case study"):
                        st.markdown(f"**Scenario:** {session['scenario']}")
                        st.markdown("**Your tasks:**")
                        for t in session["tasks"]:
                            st.markdown(f"- {t}")
                        st.markdown("**Discussion points:**")
                        for d in session["case_discussion"]:
                            st.markdown(f"- {d}")

                elif session["kind"] == "REVISION" and session.get("revision_items"):
                    with st.expander("What to revisit"):
                        for item in session["revision_items"]:
                            st.markdown(f"- {item}")

            st.write("")
