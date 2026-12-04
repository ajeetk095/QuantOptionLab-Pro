"""Session-state helpers (recent-activity log)."""

import datetime as dt

import streamlit as st

MAX_ACTIVITY = 20


def log_activity(kind: str, detail: str) -> None:
    """Record an event so the Home dashboard can show recent activity."""
    log = st.session_state.setdefault("activity", [])
    log.insert(0, {"Time": dt.datetime.now().strftime("%H:%M:%S"), "Activity": kind, "Details": detail})
    del log[MAX_ACTIVITY:]
