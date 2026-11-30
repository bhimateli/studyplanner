import streamlit as st

from core import library
from data.roles import ROLE_NAMES
from ui.style import inject_base_css, render_pdf_inline
from ui.auth_widgets import require_login, sidebar_user_badge

st.set_page_config(page_title="Resource Library", page_icon="📁", layout="wide")
inject_base_css()

user = require_login()
sidebar_user_badge(user)
is_admin = user["role"] == "admin"

ALL_DOMAINS = ["General / Cross-domain"] + ROLE_NAMES

st.title("📁 Resource Library")
st.caption("Important PDFs (interview guides, cheat-sheets, reference material) organized by domain area.")

if is_admin:
    st.subheader("⬆️ Upload a new PDF (admin only)")
    st.warning(
        "⚠️ **This file only lives on this app's running container until it's committed to GitHub.** "
        "On Streamlit Community Cloud, any restart/redeploy wipes files that aren't in the repo. After "
        "uploading, download the file below and, from your local clone, run:\n\n"
        "```\ngit add data/pdf_library\ngit commit -m \"Add resource: <name>\"\ngit push\n```\n\n"
        "then redeploy (or let auto-deploy pick up the commit) so it survives.",
        icon="⚠️",
    )
    with st.form("upload_pdf_form", clear_on_submit=True):
        domain = st.selectbox("Domain area", ALL_DOMAINS)
        uploaded = st.file_uploader("Choose a PDF", type=["pdf"])
        submitted = st.form_submit_button("Upload", use_container_width=True)
    if submitted:
        if uploaded is None:
            st.error("Please choose a PDF file first.")
        else:
            ok, msg = library.upload_pdf(
                uploaded.getvalue(), uploaded.name, domain, user["username"],
                requester_is_admin=True, allowed_domains=ALL_DOMAINS,
            )
            if ok:
                st.success(
                    f"{msg} Remember: download it below and git add/commit/push + redeploy to make it "
                    "permanent - see the warning above."
                )
            else:
                st.error(msg)
    st.divider()
else:
    st.info("Only the `admin` account can upload new resources. Everyone can browse and download what's shared below.")

st.subheader("📚 Browse resources")
domain_filter = st.selectbox("Filter by domain", ["All"] + ALL_DOMAINS)
entries = library.list_pdfs(None if domain_filter == "All" else domain_filter)

if not entries:
    st.write("No PDFs uploaded yet for this filter.")
else:
    for e in entries:
        cols = st.columns([5, 1.6, 1.6, 1.2])
        with cols[0]:
            st.markdown(f"**{e['original_name']}**")
            st.caption(
                f"Domain: {e['domain']} · Uploaded by {e['uploaded_by']} on "
                f"{e['uploaded_at'][:10]} · {e['size']/1024:.0f} KB"
            )
        with cols[1]:
            path = library.get_file_path(e["id"])
            if path:
                with open(path, "rb") as f:
                    st.download_button(
                        "⬇️ Download", f.read(), file_name=e["original_name"],
                        mime="application/pdf", key=f"dl_{e['id']}", use_container_width=True,
                    )
        with cols[2]:
            reader_key = f"reader_open_{e['id']}"
            is_open = st.session_state.get(reader_key, False)
            if st.button("🙈 Hide" if is_open else "👁️ Read here", key=f"read_{e['id']}", use_container_width=True):
                st.session_state[reader_key] = not is_open
                st.rerun()
        with cols[3]:
            if is_admin:
                if st.button("🗑️ Delete", key=f"del_{e['id']}", use_container_width=True):
                    library.delete_pdf(e["id"], requester_is_admin=True)
                    st.session_state.pop(f"reader_open_{e['id']}", None)
                    st.rerun()

        if st.session_state.get(f"reader_open_{e['id']}"):
            path = library.get_file_path(e["id"])
            if path:
                with open(path, "rb") as f:
                    render_pdf_inline(f.read())
            else:
                st.warning("File missing on disk.")

        st.write("")
