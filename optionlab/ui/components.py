"""Reusable UI building blocks shared by every page."""

import streamlit as st

from optionlab.config import DISCLAIMER


def kpi_card(value: str, label: str, sub: str = "") -> str:
    return (f'<div class="kpi-card"><div class="kpi-value">{value}</div>'
            f'<div class="kpi-label">{label}</div><div class="kpi-sub">{sub}</div></div>')


def rec_card(rec: dict) -> str:
    return (f'<div class="rec-card"><div class="rec-title">{rec["title"]}</div>'
            f'<div class="rec-verdict">{rec["verdict"]}</div>'
            f'<div class="rec-note">{rec["rule"]}</div><div class="rec-note">{rec["detail"]}</div></div>')


def disclaimer() -> str:
    return f'<div class="disclaimer"><b>Educational disclaimer.</b> {DISCLAIMER}</div>'


def empty_state(title: str, hint: str) -> None:
    st.markdown(f'<div class="empty-state" role="status"><b>{title}</b>{hint}</div>',
                unsafe_allow_html=True)


def feature_card(icon: str, title: str, description: str, page: str) -> None:
    with st.container(border=True):
        st.markdown(f"#### {icon} {title}")
        st.write(description)
        st.page_link(page, label=f"Open {title}")
