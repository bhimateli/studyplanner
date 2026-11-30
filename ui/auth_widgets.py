"""Login / signup gate shared by every page, plus the sidebar account badge."""

import streamlit as st

from core import auth, gsheets


def require_login():
    """Returns {'username':..., 'role':...} for the signed-in user, or stops the script and
    renders a login/create-account form if nobody is signed in yet."""
    user = st.session_state.get("auth_user")
    if user:
        return user

    auth.ensure_seed_admin()

    st.title("🔐 Sign in to the Interview Prep Planner")
    st.caption("New here? Use **Create account** below. Admin resources are managed by the `admin` account.")

    tab_login, tab_register = st.tabs(["Log in", "Create account"])

    with tab_login:
        with st.form("login_form"):
            u = st.text_input("Username", key="login_username")
            p = st.text_input("Password", type="password", key="login_password")
            submitted = st.form_submit_button("Log in", use_container_width=True)
        if submitted:
            result = auth.authenticate(u, p)
            if result:
                st.session_state["auth_user"] = result
                st.rerun()
            else:
                st.error("Invalid username or password.")

    with tab_register:
        with st.form("register_form"):
            u2 = st.text_input("Choose a username", key="reg_username")
            p2 = st.text_input("Choose a password", type="password", key="reg_password")
            p2b = st.text_input("Confirm password", type="password", key="reg_password_confirm")
            submitted2 = st.form_submit_button("Create account", use_container_width=True)
        if submitted2:
            if p2 != p2b:
                st.error("Passwords don't match.")
            else:
                ok, msg = auth.register(u2, p2)
                if ok:
                    st.success(f"{msg} Switch to the **Log in** tab to sign in.")
                else:
                    st.error(msg)

    st.stop()


def sidebar_user_badge(user: dict):
    with st.sidebar:
        st.markdown(f"**👤 {user['username']}**")
        st.caption(f"Role: {user['role']}")
        if gsheets.is_configured():
            st.caption("☁️ Progress storage: Google Sheets (persistent)")
        else:
            st.caption("💾 Progress storage: local file (resets on redeploy)")
        if st.button("Log out", key="logout_btn", use_container_width=True):
            del st.session_state["auth_user"]
            st.rerun()
        st.divider()
