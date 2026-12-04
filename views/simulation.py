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
    TICKER_DEFAULTS, build_recommendations, get_market_state, run_live_simulation,
)
from optionlab.ui.components import empty_state, rec_card
from optionlab.ui.state import log_activity

SOURCES = ("Manual parameters", "Live market data")
PURPLE, TEAL, ORANGE = "#6C5CE7", "#00CEC9", "#e17055"


# ---------------------------------------------------------------- configuration
def config_panel() -> tuple[dict, bool]:
    with st.form("sim_config", border=True):
        st.markdown("#### Configuration")
        source = st.radio("Underlying data", SOURCES, horizontal=True, key="sim_source",
                          help="Live mode replaces S₀, K and σ with the ticker's live spot "
                               "(ATM strike) and realised volatility.")
        a = st.columns(4)
        ticker = a[0].selectbox("Ticker (live mode)", TICKER_DEFAULTS, key="sim_ticker")
        S0 = a[1].number_input("Spot price S₀ ($)", 1.0, 10_000.0, 80.0, 1.0, key="sim_S0")
        K = a[2].number_input("Strike K ($)", 1.0, 10_000.0, 80.0, 1.0, key="sim_K")
        r = a[3].slider("Risk-free rate (%)", 0.0, 15.0, 5.5, 0.25, key="sim_r")
        b = st.columns(4)
        T = b[0].slider("Maturity (months)", 1, 24, 3, 1, key="sim_T")
        sigma = b[1].slider("Base volatility σ (%)", 1.0, 100.0, 35.0, 1.0, key="sim_sigma",
                            help="Also used as the Heston vol-of-vol, as in the research study.")
        n_sims = b[2].select_slider("Monte Carlo paths", [5_000, 10_000, 20_000, 50_000, 100_000],
                                    20_000, key="sim_n")
        steps = b[3].select_slider("Time steps", [50, 100, 250], 100, key="sim_steps")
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
    cfg = dict(source=source, ticker=ticker, S0=S0, K=K, r=r, T=T, sigma=sigma, n=n_sims, steps=steps,
               rho=rho, v0=v0, kappa=kappa, theta=theta, lamb=lamb, mu_j=mu_j, sigma_j=sigma_j, seed=int(seed))
    return cfg, run


def check_config(cfg: dict) -> list[str]:
    warnings = []
    if cfg["source"] == SOURCES[0] and not 0.2 * cfg["S0"] <= cfg["K"] <= 5 * cfg["S0"]:
        warnings.append("Strike is far from spot (outside 0.2×–5× S₀): prices sit near zero or intrinsic "
                        "value and Monte Carlo noise will dominate.")
    if 2 * cfg["kappa"] * cfg["theta"] < (cfg["sigma"] / 100) ** 2:
        warnings.append("Feller condition violated (2κθ < σ²): Heston variance can reach zero. The engine "
                        "reflects it, so results stay finite but are less accurate.")
    if cfg["n"] * cfg["steps"] > 10_000_000:
        warnings.append("This configuration is large and may take over a minute. Lower the paths or steps for a quick look.")
    return warnings


# ----------------------------------------------------------------------- engine
def run_simulation(cfg: dict, progress) -> dict:
    t0 = time.perf_counter()
    S0, K, sigma = cfg["S0"], cfg["K"], cfg["sigma"] / 100
    r, T, n, steps, seed = cfg["r"] / 100, cfg["T"] / 12, cfg["n"], cfg["steps"], cfg["seed"]
    rho, v0, kappa, theta = cfg["rho"], cfg["v0"], cfg["kappa"], cfg["theta"]
    lamb, mu_j, sigma_j = cfg["lamb"], cfg["mu_j"], cfg["sigma_j"]
    label, notes = f"{cfg['source']} · S₀ ${S0:,.2f}, K ${K:,.2f}", ""

    if cfg["source"] == SOURCES[1]:
        progress(0.05, f"Fetching {cfg['ticker']} market data…")
        state = get_market_state(cfg["ticker"])
        if state["live"]:
            S0, sigma, K = state["spot"], state["sigma"], round(state["spot"], 2)
            label = f"{cfg['ticker']} live · S₀ ${S0:,.2f}, σ {sigma * 100:.1f}%"
        else:
            notes = f"Live data for {cfg['ticker']} was unavailable, so the manual parameters were used."

    progress(0.15, "Pricing Heston options…")
    heston = {t: heston_price(S0, K, r, T, rho, t, v0, kappa, theta, sigma, n, steps, seed) for t in ("call", "put")}
    hg = {t: heston_greeks(S0, K, r, T, rho, t, h=0.5, num_paths=n, num_steps=steps, seed=seed) for t in ("call", "put")}
    progress(0.40, "Pricing Merton options…")
    merton = {t: merton_price(S0, K, r, T, lamb, t, sigma, mu_j, sigma_j, n, seed) for t in ("call", "put")}
    mg = {t: merton_greeks(S0, K, r, T, lamb, t, h=0.5, num_paths=n, seed=seed) for t in ("call", "put")}

    progress(0.60, "Validating put–call parity…")
    parity = []
    for name, px in (("Heston", heston), ("Merton", merton)):
        holds, gap, lhs, rhs = check_put_call_parity(px["call"], px["put"], S0, K, r, T)
        parity.append({"Model": name, "|C − P|": round(lhs, 4), "S₀ − K·e^(−rT)": round(rhs, 4),
                       "Gap": round(gap, 4), "Holds (< 0.05)": "Yes" if holds else "No"})
    american = binomial_american_call(S0, K, r, sigma, T)

    progress(0.70, "Simulating price paths…")
    m = min(n, 20_000)
    S_h, _ = heston_mc_paths(S0, v0, kappa, theta, sigma, rho, T, m, steps, r, seed=seed)
    S_m = merton_mc_paths(S0, r, sigma, T, lamb, mu_j, sigma_j, m, steps, seed=seed)
    sample = S_h[np.random.RandomState(0).choice(len(S_h), 25, replace=False)]

    progress(0.85, "Sweeping strikes…")
    sweep = strike_sweep(S0, r, T, rho, lamb, n, steps, seed)

    progress(0.95, "Building market view…")
    state_sim = {"spot": S0, "sigma": sigma, "r": r}
    market = run_live_simulation(state_sim, horizon_months=cfg["T"], n_paths=m, seed=seed, strike=K)
    recs = build_recommendations(state_sim, market)
    progress(1.0, "Done")

    table = pd.DataFrame([
        {"Model": mod, "Option": t.capitalize(), "Price ($)": round(px[t], 4),
         "Delta": round(g[t][0], 4), "Gamma": round(g[t][1], 4)}
        for mod, px, g in (("Heston", heston, hg), ("Merton", merton, mg)) for t in ("call", "put")
    ])
    return dict(
        cfg=cfg, S0=S0, K=K, T=T, label=label, notes=notes, run_at=dt.datetime.now().strftime("%H:%M:%S"),
        elapsed=time.perf_counter() - t0, heston=heston, merton=merton, american=american, table=table,
        parity=pd.DataFrame(parity), S_h=S_h[:, -1], S_m=S_m[:, -1], sample=sample, steps=steps,
        sweep=sweep, market=market, recs=recs,
        summary=dict(heston_call=heston["call"], merton_call=merton["call"], american_call=american,
                     parity_ok=all(row["Holds (< 0.05)"] == "Yes" for row in parity)),
    )


# ---------------------------------------------------------------------- results
def render_results(res: dict) -> None:
    st.subheader("Results")
    st.caption(f"{res['label']} · run at {res['run_at']} in {res['elapsed']:.1f}s")
    cols = st.columns(5)
    cols[0].metric("Heston call", f"${res['heston']['call']:,.2f}")
    cols[1].metric("Heston put", f"${res['heston']['put']:,.2f}")
    cols[2].metric("Merton call", f"${res['merton']['call']:,.2f}")
    cols[3].metric("Merton put", f"${res['merton']['put']:,.2f}")
    cols[4].metric("American call", f"${res['american']:,.2f}")
    st.download_button("⬇️ Download results (CSV)", res["table"].to_csv(index=False).encode(),
                       "optionlab_results.csv", "text/csv")

    t_prices, t_dist, t_sweep, t_market = st.tabs(
        ["Prices & Greeks", "Distributions & paths", "Strike sweep", "Market view & signals"])
    S0, K, T = res["S0"], res["K"], res["T"]

    with t_prices:
        st.dataframe(res["table"], hide_index=True, width="stretch")
        st.markdown("**Put–call parity**")
        st.dataframe(res["parity"], hide_index=True, width="stretch")
        st.caption("Parity holding within Monte Carlo noise confirms both engines are internally consistent.")

    with t_dist:
        fig = go.Figure()
        fig.add_trace(go.Histogram(x=res["S_h"], nbinsx=80, name="Heston S_T", opacity=0.62, marker_color=PURPLE))
        fig.add_trace(go.Histogram(x=res["S_m"], nbinsx=80, name="Merton S_T", opacity=0.62, marker_color=TEAL))
        fig.add_vline(x=K, line_dash="dash", line_color=ORANGE, annotation_text=f"Strike ${K:.0f}")
        fig.update_layout(barmode="overlay", height=400, title=f"Terminal price distribution (T = {T:.2f} yr)",
                          xaxis_title="Terminal price ($)", yaxis_title="Frequency")
        st.plotly_chart(fig, width="stretch")
        xs = np.linspace(0, T, res["steps"] + 1)
        fig2 = go.Figure([go.Scatter(x=xs, y=row, mode="lines", opacity=0.4, showlegend=False,
                                     line=dict(width=1, color=PURPLE)) for row in res["sample"]])
        fig2.add_hline(y=K, line_dash="dash", line_color=ORANGE)
        fig2.update_layout(height=400, title="Sample Heston price paths (25)",
                           xaxis_title="Time (years)", yaxis_title="Price ($)")
        st.plotly_chart(fig2, width="stretch")

    with t_sweep:
        st.dataframe(res["sweep"], hide_index=True, width="stretch")
        df = res["sweep"]
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=df["Strike (K)"], y=df["Heston Call Price"], mode="lines+markers",
                                 name="Heston", line=dict(color=PURPLE, width=3)))
        fig.add_trace(go.Scatter(x=df["Strike (K)"], y=df["Merton Call Price"], mode="lines+markers",
                                 name="Merton", line=dict(color=ORANGE, width=3)))
        fig.update_layout(height=400, title="Call price vs strike",
                          xaxis_title="Strike ($)", yaxis_title="Call price ($)")
        st.plotly_chart(fig, width="stretch")
        st.download_button("⬇️ Download strike sweep (CSV)", df.to_csv(index=False).encode(),
                           "optionlab_strike_sweep.csv", "text/csv")

    with t_market:
        mk = res["market"]
        c = st.columns(3)
        c[0].metric("P(−10% by horizon)", f"{mk['prob_down_10'] * 100:.1f}%")
        c[1].metric("P(+10% by horizon)", f"{mk['prob_up_10'] * 100:.1f}%")
        c[2].metric("Expected return", f"{mk['exp_return'] * 100:.2f}%")
        fig = go.Figure(go.Histogram(x=mk["st_terminal"], nbinsx=70, marker_color=PURPLE, opacity=0.75))
        for x, text in ((mk["ci_lo"], "5th pct"), (mk["ci_hi"], "95th pct")):
            fig.add_vline(x=x, line_dash="dot", line_color=TEAL, annotation_text=f"{text} ${x:.0f}")
        fig.update_layout(height=360, title="GBM terminal price distribution", showlegend=False,
                          xaxis_title="Terminal price ($)", yaxis_title="Frequency")
        st.plotly_chart(fig, width="stretch")
        st.markdown("**Rule-based signals** (each card shows the rule that fired)")
        cards = st.columns(3)
        for i, rec in enumerate(res["recs"]):
            cards[i % 3].markdown(rec_card(rec), unsafe_allow_html=True)


# ------------------------------------------------------------------------- page
st.title("⚡ Simulation")
st.markdown('<div class="section-note">Price European, American and barrier-style scenarios with the '
            "<b>Heston</b> stochastic-volatility and <b>Merton</b> jump-diffusion models. Defaults reproduce "
            "the original research study.</div>", unsafe_allow_html=True)

if st.button("Reset to research defaults"):
    for key in [k for k in st.session_state if k.startswith("sim_") and k != "sim_result"]:
        del st.session_state[key]
    st.rerun()

cfg, run = config_panel()

if run:
    for warning in check_config(cfg):
        st.warning(warning)
    with st.status("Running simulation…", expanded=True) as status:
        bar = st.progress(0.0, text="Starting…")
        try:
            result = run_simulation(cfg, lambda p, msg: bar.progress(p, text=msg))
            status.update(label="Simulation complete", state="complete", expanded=False)
            st.session_state["sim_result"] = result
            log_activity("Simulation", result["label"])
        except Exception as exc:  # surface a readable message instead of a traceback
            status.update(label="Simulation failed", state="error")
            st.error(f"The simulation could not finish: {exc}. Try fewer paths or reset to defaults.")

result = st.session_state.get("sim_result")
if result:
    if result["notes"]:
        st.warning(result["notes"])
    render_results(result)
else:
    empty_state("No results yet", "Set your parameters above and choose Run simulation.")
