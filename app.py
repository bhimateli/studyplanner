import streamlit as st
from datetime import date

from data.roles import ROLES, ROLE_NAMES, get_levels, get_level_data
from data.common_topics import COMMON_TRACKS
from core import storage
from core.scheduler import gather_role_topics, generate_plan, flatten_sessions, compute_alerts
from ui.style import inject_base_css
from ui.auth_widgets import require_login, sidebar_user_badge

st.set_page_config(page_title="Interview Prep Planner", page_icon="🧭", layout="wide")
inject_base_css()

user = require_login()
sidebar_user_badge(user)
username = user["username"]

st.title("🧭 Interview Prep Planner")
st.caption(
    "A personalized study timetable, question bank, and case studies for QA Automation "
    "(Junior → Architect), Java, Python, Data Science, DevOps, Scrum Master, and Product Management."
)

existing_profile = storage.get_profile(username)

if existing_profile:
    _plan_preview = generate_plan(
        existing_profile["role"], existing_profile["level"], existing_profile["employment_status"],
        existing_profile["start_date"], existing_profile["plan_weeks"],
    )
    _flat_preview = flatten_sessions(_plan_preview)
    _completed_preview = storage.get_completed_sessions(username)
    _alerts = compute_alerts(_flat_preview, _completed_preview, date.today())
    if _alerts["overdue_count"] > 0:
        st.warning(
            f"⏰ You have **{_alerts['overdue_count']}** overdue session(s) from earlier in the plan. "
            "Catch up when you can - the plan doesn't expire.",
            icon="⏰",
        )
    if _alerts["today_due_revisions"]:
        st.info("🔁 Due for revisit today: " + "; ".join(_alerts["today_due_revisions"]), icon="🔁")
    if _alerts["streak_days"] >= 2:
        st.success(f"🔥 {_alerts['streak_days']}-day streak - keep it going!", icon="🔥")

st.subheader("1. Build your profile")

with st.form("profile_form"):
    col1, col2 = st.columns(2)

    with col1:
        default_role_idx = ROLE_NAMES.index(existing_profile["role"]) if existing_profile else 0
        role = st.selectbox(
            "Target designation",
            ROLE_NAMES,
            index=default_role_idx,
            format_func=lambda r: f"{ROLES[r]['icon']} {r}",
        )
        levels = get_levels(role)
        default_level_idx = (
            levels.index(existing_profile["level"])
            if existing_profile and existing_profile.get("role") == role and existing_profile.get("level") in levels
            else 0
        )
        level = st.selectbox("Target level", levels, index=default_level_idx)

    with col2:
        default_status = existing_profile["employment_status"] if existing_profile else "working"
        employment_status = st.radio(
            "Your current situation",
            options=["working", "free"],
            index=0 if default_status == "working" else 1,
            format_func=lambda x: (
                "💼 Working professional — study only 06:00–10:00 & 19:00–22:00 on weekdays, "
                "full days on weekends"
                if x == "working"
                else "🕊️ Laid off / fully available — study 06:00–22:00 every day"
            ),
        )
        default_start = existing_profile["start_date"] if existing_profile else date.today()
        start_date = st.date_input("Plan start date", value=default_start)
        default_weeks = existing_profile["plan_weeks"] if existing_profile else get_level_data(role, level)["weeks_hint"] + 2
        plan_weeks = st.slider("Plan length (weeks)", min_value=2, max_value=16, value=int(default_weeks))

    submitted = st.form_submit_button("🚀 Generate / Update My Plan", use_container_width=True)

if submitted:
    storage.set_profile(username, role, level, employment_status, start_date, plan_weeks)
    st.success("Profile saved. Open **Study Plan** in the sidebar to see your timetable.")
    existing_profile = storage.get_profile(username)

st.divider()

profile = existing_profile
if profile:
    role = profile["role"]
    level = profile["level"]
    level_data = get_level_data(role, level)
    role_icon = ROLES[role]["icon"]
    topics = gather_role_topics(role, level)

    st.subheader("2. Your plan at a glance")

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Designation", f"{role_icon} {role}")
    m2.metric("Target level", level)
    m3.metric("Plan length", f"{profile['plan_weeks']} weeks")
    m4.metric("Core topics to cover", len(topics))

    st.markdown(
        f'<div class="planner-card"><b>What interviewers probe for at this level:</b><br>{level_data["focus"]}</div>',
        unsafe_allow_html=True,
    )

    tab1, tab2 = st.tabs(["📘 Role curriculum (this level & below)", "🌐 Required for everyone"])

    with tab1:
        by_level = {}
        for lvl, topic in topics:
            by_level.setdefault(lvl, []).append(topic)
        for lvl, lvl_topics in by_level.items():
            with st.expander(f"{lvl} ({len(lvl_topics)} topics)", expanded=(lvl == level)):
                for t in lvl_topics:
                    st.markdown(f"- {t}")

    with tab2:
        cols = st.columns(len(COMMON_TRACKS))
        for col, (track_name, track_data) in zip(cols, COMMON_TRACKS.items()):
            with col:
                st.markdown(f"**{track_data['icon']} {track_name}**")
                for t in track_data["topics"]:
                    st.markdown(f"- {t}")

    st.divider()
    st.subheader("3. Where to go next")
    c1, c2, c3, c4, c5, c6 = st.columns(6)
    with c1:
        st.page_link("pages/1_Study_Plan.py", label="📅 Study Plan", icon="📅")
    with c2:
        st.page_link("pages/2_Interview_Prep.py", label="Interview Prep", icon="❓")
    with c3:
        st.page_link("pages/3_Case_Studies.py", label="Case Studies", icon="🏗️")
    with c4:
        st.page_link("pages/4_Progress.py", label="Progress", icon="📊")
    with c5:
        st.page_link("pages/5_Resource_Library.py", label="Resource Library", icon="📁")
    with c6:
        st.page_link("pages/6_About_Author.py", label="About Author", icon="👤")
else:
    st.info("Fill out your profile above and click **Generate My Plan** to get started.")
