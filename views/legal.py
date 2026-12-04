"""Terms & Privacy — short, plain-language notice (review before public launch)."""

import streamlit as st

from optionlab.config import DISCLAIMER, EMAIL

st.title("⚖️ Terms & Privacy")
st.subheader("Terms of use")
st.write(DISCLAIMER)
st.write("The software is provided under the MIT licence, without warranty of any kind.")
st.subheader("Privacy")
st.markdown(
    "- The app has no accounts and does not store personal data on a server.\n"
    "- Simulation settings and results live only in your browser session.\n"
    "- Market data is requested from public providers (Yahoo Finance via yfinance, Stooq); "
    "those services see the ticker you request.\n"
    f"- Messages sent through the contact form are emailed to {EMAIL} and used only to reply."
)
