import streamlit as st

from core import storage
from data.roles import ROLES, ROLE_NAMES
from data.case_studies import CASE_STUDIES
from ui.style import inject_base_css
from ui.auth_widgets import require_login, sidebar_user_badge

st.set_page_config(page_title="Case Studies", page_icon="🏗️", layout="wide")
inject_base_css()

user = require_login()
sidebar_user_badge(user)
username = user["username"]

st.title("🏗️ Case Studies")
st.caption("Scenario-based practice for system design, troubleshooting, and leadership judgment calls.")

profile = storage.get_profile(username)
default_role = profile["role"] if profile else ROLE_NAMES[0]

role = st.selectbox(
    "Designation",
    ROLE_NAMES,
    index=ROLE_NAMES.index(default_role),
    format_func=lambda r: f"{ROLES[r]['icon']} {r}",
)

cases = CASE_STUDIES.get(role, [])
completed = storage.get_completed_case_studies(username)

st.subheader(f"{len(cases)} case stud{'y' if len(cases) == 1 else 'ies'} for {role}")

for idx, cs in enumerate(cases):
    case_key = f"{role}::{idx}::{cs['title']}"
    is_done = case_key in completed
    card_class = "planner-card done" if is_done else "planner-card"

    st.markdown(
        f'<div class="{card_class}"><b>{cs["title"]}</b> &nbsp; '
        f'<span class="role-badge">{cs["level"]}</span></div>',
        unsafe_allow_html=True,
    )

    with st.expander("Open case study", expanded=False):
        st.markdown(f"**Scenario:** {cs['scenario']}")
        st.markdown("**Your tasks:**")
        for t in cs["tasks"]:
            st.markdown(f"- {t}")
        st.markdown("**Discussion points to think through out loud:**")
        for d in cs["discussion"]:
            st.markdown(f"- {d}")

        new_val = st.checkbox("Mark as practiced", value=is_done, key=f"case_{case_key}")
        if new_val != is_done:
            storage.toggle_case_study(username, case_key, new_val)
            st.rerun()

    st.write("")
