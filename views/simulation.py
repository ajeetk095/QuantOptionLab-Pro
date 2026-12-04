"""Simulation — configure, validate, run and review option-pricing simulations."""

from __future__ import annotations

import datetime as dt
import time

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import streamlit as st

from optionlab.core.pricing import (
    binomial_american_call, check_put_call_parity, heston_greeks, heston_mc_paths,
    heston_price, merton_greeks, merton_mc_paths, merton_price, strike_sweep,
)
from optionlab.services.live_engine import (
    build_recommendations, get_market_state, run_live_simulation,
)
from optionlab.services.market_universe import CURRENCY, CURRENCY_SYMBOL
from optionlab.ui.components import empty_state, rec_card
from optionlab.ui.market_selector import select_market_ticker
from optionlab.ui.state import log_activity

SOURCES = ("Manual parameters", "Live market data")
PURPLE, TEAL, ORANGE = "#A78BFA", "#22D3EE", "#FB923C"


def config_panel() -> tuple[dict, bool]:
    with st.form("sim_config", border=True):
        st.markdown("#### Configuration")
        source = st.radio("Underlying data", SOURCES, horizontal=True, key="sim_source",
                          help="Live mode uses the selected company's live quote and realised volatility.")
        country, ticker = select_market_ticker("simulation")

        a = st.columns(4)
        S0 = a[0].number_input(f"Spot price S₀ ({CURRENCY[country]})", 0.01, 10_000_000.0, 80.0, 1.0, key=f"sim_S0_{country}_{ticker}")
        K = a[1].number_input(f"Strike K ({CURRENCY[country]})", 0.01, 10_000_000.0, 80.0, 1.0, key=f"sim_K_{country}_{ticker}")
        r = a[2].slider("Risk-free rate (%)", 0.0, 15.0, 5.5, 0.25, key="sim_r")
        T = a[3].slider("Maturity (months)", 1, 24, 3, 1, key="sim_T")

        b = st.columns(3)
        sigma = b[0].slider("Base volatility σ (%)", 1.0, 100.0, 35.0, 1.0, key="sim_sigma")
        n_sims = b[1].select_slider("Monte Carlo paths", [5_000, 10_000, 20_000, 50_000, 100_000], 20_000, key="sim_n")
        steps = b[2].select_slider("Time steps", [50, 100, 250], 100, key="sim_steps")

        with st.expander("Model parameters and random seed"):
            h = st.columns(4)
            rho = h[0].slider("Heston correlation ρ", -0.95, 0.0, -0.30, 0.05, key="sim_rho")
            v0 = h[1].number_input("Initial variance ν₀", 0.001, 1.0, 0.032, format="%.3f", key="sim_v0")
            kappa = h[2].number_input("Mean reversion κ", 0.1, 10.0, 1.85, format="%.2f", key="sim_kappa")
            theta = h[3].number_input("Long-run variance θ", 0.001, 1.0, 0.045, format="%.3f", key="sim_theta")
            m = st.columns(4)
            lamb = m[0].slider("Merton jump intensity λ", 0.0, 3.0, 0.75, 0.05, key="sim_lamb")
            mu_j = m[1].number_input("Jump mean µ", -2.0, 0.0, -0.5, 0.05, key="sim_mu")
            sigma_j = m[2].number_input("Jump volatility δ", 0.0, 1.0, 0.22, 0.01, key="sim_sj")
            seed = m[3].number_input("Random seed", 0, 10_000, 42, key="sim_seed")
        run = st.form_submit_button("▶ Run simulation", type="primary")

    cfg = dict(source=source, country=country, ticker=ticker, currency=CURRENCY[country],
               currency_symbol=CURRENCY_SYMBOL[country], S0=S0, K=K, r=r, T=T,
               sigma=sigma, n=n_sims, steps=steps, rho=rho, v0=v0, kappa=kappa,
               theta=theta, lamb=lamb, mu_j=mu_j, sigma_j=sigma_j, seed=int(seed))
    return cfg, run
