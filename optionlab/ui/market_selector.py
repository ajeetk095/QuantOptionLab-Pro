"""Shared country and ticker selectors for live-market pages."""

import streamlit as st

from optionlab.services.market_universe import MARKET_UNIVERSES


def select_market_ticker(key: str) -> tuple[str, str]:
    """Render a country selector and a country-specific ticker selector."""
    country_col, ticker_col = st.columns([1, 2])
    country = country_col.selectbox(
        "Market / country",
        tuple(MARKET_UNIVERSES),
        key=f"{key}_country",
    )
    ticker = ticker_col.selectbox(
        "Company or market ticker",
        MARKET_UNIVERSES[country],
        key=f"{key}_ticker_{country}",
        help="Global and Indian company universes each contain 100 curated tickers; benchmark indices are included too.",
    )
    return country, ticker
