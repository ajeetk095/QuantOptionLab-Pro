"""OptionLab Pro — application entry point.

Owns everything global (page config, theme, header, navigation, footer); each page in
``views/`` owns its own controls, so the sidebar contains navigation only.
"""

import streamlit as st

from optionlab import config as C
from optionlab.ui.layout import render_breadcrumb, render_footer, render_header
from optionlab.ui.theme import apply_theme

st.set_page_config(
    page_title=f"{C.APP_NAME} — Option Pricing Lab",
    page_icon=C.APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)

page = st.navigation({
    "Overview": [
        st.Page("views/home.py", title="Home", icon="🏠", default=True),
    ],
    "Analysis": [
        st.Page("views/simulation.py", title="Simulation", icon="⚡", url_path="simulation"),
        st.Page("views/explainability.py", title="AI Explainability", icon="🔍", url_path="explainability"),
        st.Page("views/market_data.py", title="Real-Time Data", icon="📡", url_path="market-data"),
    ],
    "Learn & resources": [
        st.Page("views/learn.py", title="Learn", icon="🎓", url_path="learn"),
        st.Page("views/assistant.py", title="AI Assistant", icon="🤖", url_path="assistant"),
        st.Page("views/report.py", title="Research Report", icon="📄", url_path="report"),
        st.Page("views/presentation.py", title="Presentation", icon="🎞️", url_path="presentation"),
        st.Page("views/documentation.py", title="Documentation", icon="📚", url_path="documentation"),
    ],
    "About": [
        st.Page("views/about.py", title="About & Contact", icon="👨‍💻", url_path="about"),
        st.Page("views/legal.py", title="Terms & Privacy", icon="⚖️", url_path="legal"),
    ],
})

apply_theme()
render_header()
render_breadcrumb(page.title)
page.run()
render_footer()
