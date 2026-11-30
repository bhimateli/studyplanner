import streamlit as st

from ui.style import inject_base_css
from ui.auth_widgets import require_login, sidebar_user_badge

st.set_page_config(page_title="About Author", page_icon="👤", layout="wide")
inject_base_css()

user = require_login()
sidebar_user_badge(user)

st.title("👤 About the Author")

st.markdown(
    """
    <div class="planner-card">
        <div style="font-size:1.2rem;font-weight:700;">Bhimashankar Teli</div>
        <div style="color:#6B7280;margin-top:0.25rem;">Creator of the Interview Prep Planner</div>
        <div style="margin-top:0.75rem;">
            📧 <a href="mailto:bteli.selenium@gmail.com">bteli.selenium@gmail.com</a><br>
            🔗 <a href="https://www.linkedin.com/in/bhimashankar-teli-00634447/" target="_blank">
                linkedin.com/in/bhimashankar-teli-00634447
            </a>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)
