"""🔍 Explainability dashboard — live-market context and option sensitivity."""

import numpy as np
import streamlit as st
import plotly.graph_objects as go

from optionlab.core.pricing import merton_price
from optionlab.services.live_engine import DEMO_PARAMS, get_market_state
from optionlab.services.market_universe import CURRENCY, CURRENCY_SYMBOL
from optionlab.ui.market_selector import select_market_ticker

st.title("🔍 AI Explainability Dashboard")
st.markdown('<div class="section-note">Explore how a selected market underlying and its realised volatility affect illustrative option prices. Model outputs are educational scenarios, not trading advice.</div>', unsafe_allow_html=True)

country, ticker = select_market_ticker("explainability")
@st.cache_data(ttl=300, show_spinner="Fetching selected market data…")
def cached_state(symbol: str):
    return get_market_state(symbol, 120)

state = cached_state(ticker)
if state["live"]:
    default_spot, default_sigma = float(state["spot"]), float(state["sigma"])
    st.success(f"Using provider data for {country} · {ticker}. Quote may be delayed; realised volatility uses recent daily closes.")
else:
    default_spot, default_sigma = DEMO_PARAMS["spot"], DEMO_PARAMS["sigma"]
    st.warning(f"Live data for {ticker} is unavailable. Demo defaults are shown and do not represent the selected company.")

symbol = CURRENCY_SYMBOL[country]
with st.form("base_scenario", border=True):
    st.markdown("#### 🎛️ Scenario parameters")
    c1, c2, c3, c4 = st.columns(4)
    spot = c1.number_input(f"Spot S₀ ({CURRENCY[country]})", min_value=0.01, value=float(default_spot), step=max(float(default_spot) * .01, .01), key=f"x_S0_{country}_{ticker}")
    strike = c2.number_input(f"Strike K ({CURRENCY[country]})", min_value=0.01, value=float(default_spot), step=max(float(default_spot) * .01, .01), key=f"x_K_{country}_{ticker}")
    rate = c3.slider("Risk-free rate r (%)", 0.0, 15.0, 5.5, 0.25) / 100
    maturity = c4.slider("Maturity T (months)", 1, 24, 3, 1) / 12
    c5, c6 = st.columns(2)
    sigma = c5.slider("Annualised volatility σ (%)", 1.0, 100.0, float(np.clip(default_sigma * 100, 1, 100)), 1.0) / 100
    jumps = c6.slider("Merton jump intensity λ", 0.0, 3.0, 0.75, 0.05)
    submitted = st.form_submit_button("Update analysis", type="primary", width="stretch")

st.caption(f"Scenario underlying: **{country} · {ticker}** · Currency: {CURRENCY[country]} · Data mode: {'provider' if state['live'] else 'demo'}")
spots = np.linspace(max(spot * .6, .01), spot * 1.4,  nine := 9)
call_prices = [merton_price(float(s), strike, rate, maturity, jumps, "call", sigma,
                            num_paths=5_000, seed=42) for s in spots]
put_prices = [merton_price(float(s), strike, rate, maturity, jumps, "put", sigma,
                           num_paths=5_000, seed=42) for s in spots]
fig = go.Figure()
fig.add_trace(go.Scatter(x=spots, y=call_prices, mode="lines+markers", name="Merton call", line=dict(color="#22D3EE", width=3)))
fig.add_trace(go.Scatter(x=spots, y=put_prices, mode="lines+markers", name="Merton put", line=dict(color="#A78BFA", width=3)))
fig.add_vline(x=spot, line_dash="dash", line_color="#FB923C", annotation_text="Selected spot")
fig.update_layout(height=430, title="Option price sensitivity to underlying spot",
                  xaxis_title=f"Underlying spot ({CURRENCY[country]})", yaxis_title=f"Illustrative option premium ({CURRENCY[country]})")
st.plotly_chart(fig, width="stretch")
current_call = merton_price(spot, strike, rate, maturity, jumps, "call", sigma, num_paths=10_000, seed=42)
current_put = merton_price(spot, strike, rate, maturity, jumps, "put", sigma, num_paths=10_000, seed=42)
metrics = st.columns(3)
metrics[0].metric("Illustrative Merton call", f"{symbol}{current_call:,.2f}")
metrics[1].metric("Illustrative Merton put", f"{symbol}{current_put:,.2f}")
metrics[2].metric("Volatility input", f"{sigma:.1%}")
st.caption("Prices are Monte Carlo model estimates using the selected inputs, not exchange option quotes. Realised volatility is not implied volatility; provider quotes may be delayed.")
