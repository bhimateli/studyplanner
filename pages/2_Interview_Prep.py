import random

import streamlit as st

from core import storage
from data.roles import ROLES, ROLE_NAMES
from data.common_topics import COMMON_TRACK_NAMES
from data.questions import INTERVIEW_QUESTIONS, COMMON_TRACK_QUESTIONS
from ui.style import inject_base_css, render_mermaid
from ui.auth_widgets import require_login, sidebar_user_badge

st.set_page_config(page_title="Interview Prep", page_icon="❓", layout="wide")
inject_base_css()

user = require_login()
sidebar_user_badge(user)
username = user["username"]

st.title("❓ Interview Question Bank")
st.caption("Role-specific questions plus the Cloud / Kubernetes / CI-CD / Database / GenAI-LLM-RAG questions every candidate gets asked.")

profile = storage.get_profile(username)
default_role = profile["role"] if profile else ROLE_NAMES[0]

col1, col2 = st.columns([2, 1])
with col1:
    role = st.selectbox(
        "Designation",
        ROLE_NAMES,
        index=ROLE_NAMES.index(default_role),
        format_func=lambda r: f"{ROLES[r]['icon']} {r}",
    )
with col2:
    source = st.radio("Question source", ["Role-specific", "Common tracks"], horizontal=True)

if source == "Role-specific":
    bank = INTERVIEW_QUESTIONS.get(role, [])
    levels_present = sorted(set(item["level"] for item in bank), key=lambda l: bank.index(next(i for i in bank if i["level"] == l)))
    categories_present = sorted(set(item.get("category") for item in bank if item.get("category")))

    f1, f2, f3 = st.columns([1.2, 1.2, 1.6])
    with f1:
        level_filter = st.multiselect("Filter by level", levels_present, default=levels_present)
    with f2:
        if categories_present:
            category_filter = st.multiselect("Filter by category", categories_present, default=categories_present)
        else:
            category_filter = None
    with f3:
        search = st.text_input("Search question text", "")

    filtered = [
        q for q in bank
        if q["level"] in level_filter
        and (category_filter is None or not q.get("category") or q.get("category") in category_filter)
        and search.lower() in q["q"].lower()
    ]

    if st.button("🎲 Quiz me with a random question"):
        if filtered:
            st.session_state["quiz_pick"] = random.choice(filtered)
    if "quiz_pick" in st.session_state and st.session_state["quiz_pick"] in filtered:
        q = st.session_state["quiz_pick"]
        tag = f" · {q['category']}" if q.get("category") else ""
        st.markdown(f'<div class="planner-card"><b>🎤 {q["q"]}</b> <br><i>Level: {q["level"]}{tag}</i></div>', unsafe_allow_html=True)
        with st.expander("Reveal model answer"):
            st.markdown(q["a"])
            if q.get("diagram"):
                render_mermaid(q["diagram"])
        st.divider()

    st.subheader(f"{len(filtered)} question(s)")
    for q in filtered:
        tag = f" ({q['category']})" if q.get("category") else ""
        with st.expander(f"[{q['level']}]{tag} {q['q']}"):
            st.markdown(q["a"])
            if q.get("diagram"):
                st.markdown("**Architecture diagram:**")
                render_mermaid(q["diagram"])

else:
    track = st.selectbox("Common track", COMMON_TRACK_NAMES)
    bank = COMMON_TRACK_QUESTIONS.get(track, [])
    search = st.text_input("Search question text", "")
    filtered = [q for q in bank if search.lower() in q["q"].lower()]

    st.subheader(f"{len(filtered)} question(s) - everyone gets these regardless of role")
    for q in filtered:
        with st.expander(q["q"]):
            st.markdown(q["a"])
            if q.get("diagram"):
                st.markdown("**Architecture diagram:**")
                render_mermaid(q["diagram"])
