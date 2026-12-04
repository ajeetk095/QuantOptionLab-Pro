"""Home — overview dashboard: orientation, key metrics, recent activity and insights."""

import pandas as pd
import streamlit as st

from optionlab.content.research import BASELINE_KPIS, FEATURES, HIGHLIGHTS
from optionlab.ui.components import empty_state, feature_card, kpi_card, rec_card

res = st.session_state.get("sim_result")

# ---- Hero -----------------------------------------------------------------
st.markdown(
    """<div class="hero">
    <h1>OptionLab Pro</h1>
    <div class="hero-tagline">Price options under stochastic volatility and jump-diffusion.</div>
    <p>An interactive lab built on a master's-level research project. Compare the Heston and
    Merton models against Black-Scholes, check results with put–call parity and Greeks, and
    export what you find.</p>
    <div class="hero-stats">
      <div><b>2 models</b><span>Heston · Merton</span></div>
      <div><b>100,000+</b><span>Monte Carlo paths</span></div>
      <div><b>Q5–Q15</b><span>baseline results</span></div>
    </div></div>""",
    unsafe_allow_html=True,
)
cta, cta2, _ = st.columns([1, 1, 3])
if cta.button("Run a simulation", type="primary", width="stretch"):
    st.switch_page("views/simulation.py")
cta2.page_link("views/report.py", label="Read the report", icon="📄")

# ---- Quick overview -------------------------------------------------------
st.subheader("Research baseline")
st.caption("Headline results from the original study: S₀ = $80, K = $80, r = 5.5%, σ = 35%, T = 3 months.")
for col, (value, label, sub) in zip(st.columns(6), BASELINE_KPIS):
    col.markdown(kpi_card(value, label, sub), unsafe_allow_html=True)

st.subheader("Latest simulation")
if res:
    s = res["summary"]
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Heston call", f"${s['heston_call']:,.2f}")
    m2.metric("Merton call", f"${s['merton_call']:,.2f}")
    m3.metric("American call", f"${s['american_call']:,.2f}")
    m4.metric("Put–call parity", "Holds" if s["parity_ok"] else "Check")
    st.caption(f"{res['label']} · run at {res['run_at']}")
    st.page_link("views/simulation.py", label="Open full results", icon="⚡")
else:
    empty_state("No simulation yet", "Run one on the Simulation page and a summary will appear here.")

# ---- Feature access -------------------------------------------------------
st.subheader("Explore")
for row in (FEATURES[:3], FEATURES[3:]):
    for col, feature in zip(st.columns(3), row):
        with col:
            feature_card(*feature)

# ---- Recent activity ------------------------------------------------------
st.subheader("Recent activity")
activity = st.session_state.get("activity", [])
if activity:
    st.dataframe(pd.DataFrame(activity[:5]), hide_index=True, width="stretch")
else:
    empty_state("Nothing yet", "Your simulations from this session will be listed here.")

# ---- Insights -------------------------------------------------------------
st.subheader("Insights")
c1, c2, c3 = st.columns(3)
with c1:
    st.markdown("**Performance highlights**")
    for item in HIGHLIGHTS:
        st.markdown(f"- {item}")
with c2:
    st.markdown("**Signals from your last run**")
    if res:
        for rec in res["recs"][:3]:
            st.markdown(rec_card(rec), unsafe_allow_html=True)
    else:
        st.caption("Run a simulation to generate rule-based signals.")
with c3:
    st.markdown("**Alerts**")
    st.info("Monte Carlo prices move by a few cents between seeds. Use 100,000 paths for report-grade figures.")
    if res and res["notes"]:
        st.warning(res["notes"])
