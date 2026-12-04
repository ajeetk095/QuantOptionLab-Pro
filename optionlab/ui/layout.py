"""Global page chrome: header, breadcrumb and footer."""

import datetime as dt

import streamlit as st

from optionlab import config as C


def render_header() -> None:
    brand, help_col = st.columns([6, 1], vertical_alignment="center")
    brand.markdown(
        f'<div class="app-header" role="banner"><span class="brand-logo" aria-hidden="true">'
        f'{C.APP_ICON}</span><div><div class="brand-name">{C.APP_NAME}</div>'
        f'<div class="brand-tag">{C.APP_TAGLINE}</div></div></div>',
        unsafe_allow_html=True,
    )
    with help_col.popover("Help", icon="❔"):
        st.page_link("views/learn.py", label="How the models work", icon="🎓")
        st.page_link("views/documentation.py", label="Documentation", icon="📚")
        st.page_link("views/about.py", label="Contact", icon="✉️")


def render_breadcrumb(title: str) -> None:
    if title == "Home":
        return
    st.markdown(
        f'<nav class="breadcrumb" aria-label="Breadcrumb">Home / '
        f'<span aria-current="page">{title}</span></nav>',
        unsafe_allow_html=True,
    )


def render_footer() -> None:
    st.divider()
    about, resources, support = st.columns([2, 1, 1])
    about.markdown(
        f'<div class="app-footer" role="contentinfo"><b>{C.APP_NAME}</b> · v{C.VERSION}<br>'
        f'© {dt.date.today().year} {C.AUTHOR}. MIT licence.<br>{C.DISCLAIMER}</div>',
        unsafe_allow_html=True,
    )
    with resources:
        st.caption("Resources")
        st.page_link("views/documentation.py", label="Documentation", icon="📚")
        st.page_link("views/learn.py", label="Learn", icon="🎓")
        st.page_link("views/report.py", label="Research report", icon="📄")
    with support:
        st.caption("Support")
        st.page_link("views/about.py", label="Contact", icon="✉️")
        st.page_link("views/legal.py", label="Terms & Privacy", icon="⚖️")
        st.markdown(f"[GitHub]({C.GITHUB})")
