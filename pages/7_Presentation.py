"""🎞️ Presentation — downloadable slides and overview."""

from pathlib import Path

import streamlit as st

from utils.theme import apply_theme, render_badge_bar

st.set_page_config(page_title="Presentation — OptionLab Pro", page_icon="🎞️", layout="wide")
apply_theme()
render_badge_bar()

st.title("🎞️ OptionLab Pro Presentation")
st.caption("Beyond Black-Scholes — Stochastic Volatility & Jump-Diffusion Option Pricing")
st.markdown(
    "Download the project presentation in PDF or PowerPoint format. The slides summarize "
    "the research motivation, Heston and Merton models, Monte Carlo methodology, results, "
    "and conclusions."
)

project_root = Path(__file__).resolve().parents[1]
assets = (
    ("ppt/OptionLab_Pro_Presentation.pdf", "⬇️ Download presentation (PDF)", "application/pdf"),
    (
        "ppt/OptionLab_Pro_Presentation.pptx",
        "⬇️ Download editable slides (PowerPoint)",
        "application/vnd.openxmlformats-officedocument.presentationml.presentation",
    ),
)

available = []
for relative_path, label, mime_type in assets:
    asset_path = project_root / relative_path
    if asset_path.is_file():
        available.append((asset_path, label, mime_type))

if available:
    columns = st.columns(len(available))
    for column, (asset_path, label, mime_type) in zip(columns, available):
        with asset_path.open("rb") as asset:
            column.download_button(
                label=label,
                data=asset.read(),
                file_name=asset_path.name,
                mime=mime_type,
                use_container_width=True,
            )
else:
    st.warning("Presentation files are not included in this deployment.")

st.subheader("What the presentation covers")
st.markdown(
    """
    - Research motivation and limitations of the Black–Scholes assumptions
    - Heston stochastic-volatility and Merton jump-diffusion models
    - Monte Carlo pricing methodology and validation checks
    - Headline option-pricing and barrier-option results
    - Insights, recommendations, and future research directions
    """
)
