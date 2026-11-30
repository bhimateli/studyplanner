"""Shared CSS, theming helpers, and the Mermaid.js / PDF renderers used across pages."""

import base64

import streamlit as st
import streamlit.components.v1 as components

KIND_COLORS = {
    "CORE": "#4F6BFF",
    "PRACTICE": "#17A673",
    "COMMON": "#B5801A",
    "MOCK": "#C23B6B",
    "CASE_STUDY": "#7A4FE0",
    "REVISION": "#3A8DAD",
    "READING": "#6B7280",
}

KIND_ICONS = {
    "CORE": "📘",
    "PRACTICE": "🛠️",
    "COMMON": "☁️",
    "MOCK": "🎤",
    "CASE_STUDY": "🏗️",
    "REVISION": "🔁",
    "READING": "📖",
}


def inject_base_css():
    st.markdown(
        """
        <style>
        .block-container { padding-top: 2rem; }

        .planner-card {
            background: #F7F8FC;
            border: 1px solid #E4E7F2;
            border-radius: 14px;
            padding: 1.1rem 1.3rem;
            margin-bottom: 0.9rem;
        }
        .planner-card.done {
            background: #F0FBF6;
            border-color: #BCEBD6;
        }
        .session-pill {
            display: inline-block;
            padding: 0.15rem 0.6rem;
            border-radius: 999px;
            font-size: 0.75rem;
            font-weight: 600;
            color: white;
            margin-right: 0.4rem;
        }
        .role-badge {
            display: inline-block;
            padding: 0.3rem 0.8rem;
            border-radius: 10px;
            background: #EEF1FD;
            color: #37407A;
            font-weight: 600;
            font-size: 0.9rem;
        }
        .time-chip {
            font-family: monospace;
            font-size: 0.85rem;
            color: #4B5563;
            background: #ECEEF5;
            padding: 0.1rem 0.5rem;
            border-radius: 6px;
        }
        h1, h2, h3 { letter-spacing: -0.01em; }
        </style>
        """,
        unsafe_allow_html=True,
    )


def kind_pill(kind: str, label: str) -> str:
    color = KIND_COLORS.get(kind, "#4F6BFF")
    icon = KIND_ICONS.get(kind, "")
    return f'<span class="session-pill" style="background:{color}">{icon} {label}</span>'


def render_mermaid(code: str, height: int = 320):
    html = f"""
    <div class="mermaid" style="display:flex;justify-content:center;">{code}</div>
    <script src="https://cdn.jsdelivr.net/npm/mermaid@10.9.1/dist/mermaid.min.js"></script>
    <script>
        mermaid.initialize({{ startOnLoad: true, theme: "neutral" }});
    </script>
    """
    components.html(html, height=height, scrolling=True)


def render_pdf_inline(file_bytes: bytes, height: int = 650):
    """Embeds a PDF directly in the page (as a base64 data URI) so it can be read without downloading."""
    b64 = base64.b64encode(file_bytes).decode("utf-8")
    html = f"""
    <iframe src="data:application/pdf;base64,{b64}" width="100%" height="{height}"
            style="border:1px solid #E4E7F2;border-radius:10px;" type="application/pdf"></iframe>
    """
    components.html(html, height=height + 10, scrolling=True)
