"""📡 Real-Time Data page — global and Indian market context."""

import datetime as dt

import numpy as np
import streamlit as st
import plotly.graph_objects as go

from optionlab.services.live_engine import DEMO_PARAMS, get_market_state
from optionlab.services.market_universe import CURRENCY, CURRENCY_SYMBOL
from optionlab.ui.market_selector import select_market_ticker

st.title("📡 Real-Time Market Data")
st.markdown(
    '<div class="section-note">Choose a country and one of its curated top-100 company tickers '
    'or a major market index. Quotes and history are retrieved from Yahoo Finance via yfinance; '
    'availability and quote delay depend on the exchange and provider.</div>',
    unsafe_allow_html=True,
)

country, ticker = select_market_ticker("market_data")
history_days = st.slider("History (days)", 30, 365, 120, 30, key="market_history_days")
if st.button("Refresh data", key="refresh_market_data"):
    st.cache_data.clear()

@st.cache_data(ttl=300, show_spinner="Fetching market history…")
def cached_market_state(symbol: str, days: int):
    return get_market_state(symbol, days)

state = cached_market_state(ticker, history_days)
currency = state.get("quote", {}).get("currency", CURRENCY[country]) if state["live"] else CURRENCY[country]
symbol = CURRENCY_SYMBOL[country]
if state["live"] and state.get("hist") is not None:
    hist = state["hist"].tail(history_days)
    spot = float(state["spot"])
    mode = "🟢 Provider quote available (may be delayed)"
else:
    st.warning(
        f"Live data for {ticker} is unavailable. Showing clearly labelled demo data; "
        f"the fallback uses the research-study assumptions (S₀={DEMO_PARAMS['spot']}, "
        f"σ={DEMO_PARAMS['sigma']:.0%}) and is not a quote for the selected ticker."
    )
    dates = __import__("pandas").bdate_range(end=dt.datetime.now().date(), periods=history_days)
    rng = np.random.default_rng(42)
    prices = DEMO_PARAMS["spot"] * np.exp(np.cumsum(rng.normal(0.0003, DEMO_PARAMS["sigma"] / np.sqrt(252), history_days)))
    hist = __import__("pandas").DataFrame({"close": prices}, index=dates.rename("date"))
    spot = float(hist["close"].iloc[-1])
    mode = "🟡 Demo fallback (not live market data)"

returns = np.log(hist["close"]).diff().dropna()
ann_vol = float(returns.std() * np.sqrt(252)) if len(returns) else 0.0
ann_ret = float(returns.mean() * 252) if len(returns) else 0.0
st.caption(f"Selected: **{country} · {ticker}** · {mode} · Data checked {dt.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")

k1, k2, k3, k4 = st.columns(4)
k1.metric("Latest price", f"{symbol}{spot:,.2f}", help=f"Quote currency: {currency}")
k2.metric("Annualised volatility", f"{ann_vol * 100:.1f}%", "Realised from available daily history")
k3.metric("Annualised mean return", f"{ann_ret * 100:.1f}%")
k4.metric("History points", f"{len(hist):,}")

fig = go.Figure(go.Scatter(x=hist.index, y=hist["close"], name=f"{ticker} close",
                           line=dict(color="#A78BFA", width=2)))
fig.update_layout(height=420, title=f"{ticker} — closing price history ({history_days} days)",
                  xaxis_title="Date", yaxis_title=f"Price ({currency})")
st.plotly_chart(fig, width="stretch")

fig2 = go.Figure()
for window, color in [(21, "#22D3EE"), (63, "#A78BFA")]:
    rolling = hist["close"].pct_change().rolling(window).std() * np.sqrt(252)
    fig2.add_trace(go.Scatter(x=hist.index, y=rolling, name=f"{window}-day rolling volatility",
                              line=dict(color=color, width=2)))
fig2.add_hline(y=ann_vol, line_dash="dash", annotation_text="Full-history volatility")
fig2.update_layout(height=380, title="Rolling annualised volatility",
                   xaxis_title="Date", yaxis_title="Annualised volatility")
st.plotly_chart(fig2, width="stretch")
st.info("Use the same country and ticker on Simulation or AI Explainability to build a scenario from the selected market data. Historical volatility is an estimate, not implied volatility or a forecast.")
