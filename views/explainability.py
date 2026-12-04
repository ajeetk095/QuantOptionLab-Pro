"""🔍 AI Explainability Dashboard — sensitivity, greeks, scenario testing."""

import numpy as np
import pandas as pd
import streamlit as st
import plotly.graph_objects as go

from optionlab.core.pricing import (
    heston_price, merton_price, heston_greeks, merton_greeks,
    MU_J_Merton, SIGMA_J_Merton,
)

st.title("🔍 AI Explainability Dashboard")
st.markdown('<div class="section-note">Understand <i>why</i> the models produce their prices: '
            'one-factor sensitivity analysis, Greeks across spot, correlation impact and '
            'interactive what-if scenario testing.</div>', unsafe_allow_html=True)

with st.form("base_scenario"):
    st.markdown("#### 🎛️ Base scenario")
    c1, c2, c3, c4 = st.columns(4)
    S0 = c1.number_input("Spot S₀", 1.0, 5_000.0, 80.0, 1.0, key="x_S0")
    K = c2.number_input("Strike K", 1.0, 5_000.0, 80.0, 1.0, key="x_K")
    r = c3.slider("Risk-free rate r (%)", 0.0, 15.0, 5.5, 0.25) / 100
    T = c4.slider("Maturity T (months)", 1, 24, 3, 1) / 12
    c5, c6, c7, c8 = st.columns(4)
    sigma = c5.slider("Volatility σ (%)", 1.0, 100.0, 35.0, 1.0) / 100
    rho = c6.slider("Heston ρ", -0.95, 0.0, -0.30, 0.05)
    lamb = c7.slider("Merton λ", 0.0, 3.0, 0.75, 0.05)
    c8.write("")
    c8.form_submit_button("Update analysis", type="primary", width="stretch")
n_sims = 10_000
seed = 42
