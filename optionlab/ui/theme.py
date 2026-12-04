"""Design tokens and global CSS — one place defines spacing, colours, radius and shadows."""

import streamlit as st

CSS = """
<style>
:root{
  color-scheme:dark;
  --primary:#A78BFA; --accent:#22D3EE; --good:#34D399; --warn:#FB923C;
  --bg:#0B1020; --card:#141B2D; --text:#F1F5F9; --muted:#B6C2D2; --border:#2B3650;
  --radius:14px; --radius-sm:8px; --shadow:0 4px 16px rgba(0,0,0,.28);
  --s1:.25rem; --s2:.5rem; --s3:1rem; --s4:1.5rem; --s5:2rem;
}
html, body, .stApp,
[data-testid="stAppViewContainer"],
[data-testid="stHeader"]{ background:var(--bg) !important; color:var(--text); }
[data-testid="stSidebar"], [data-testid="stSidebarContent"]{
  background:#101729 !important; color:var(--text) !important;
}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
[data-testid="stSidebar"] label{ color:var(--text); }
[data-testid="stSidebarNav"]{ background:transparent; }
[data-testid="stSidebarNav"] a{ color:var(--muted) !important; }
[data-testid="stSidebarNav"] a[aria-current="page"]{
  color:var(--primary) !important; background:rgba(167,139,250,.14);
}
.stApp header{ background:transparent; }
.block-container{ max-width:1200px; padding-top:var(--s3); padding-bottom:var(--s4); }
.stMarkdown, .stText, [data-testid="stCaptionContainer"], label{ color:var(--text); }
h1,h2,h3,h4,h5,h6{ color:var(--text); }
a{ color:var(--accent); }
[data-testid="stMetricValue"]{ color:var(--primary); }
[data-testid="stDataFrame"], [data-testid="stTable"]{
  border:1px solid var(--border); border-radius:var(--radius-sm); overflow:hidden;
}
:focus-visible{ outline:3px solid var(--primary) !important; outline-offset:2px; }
@media (prefers-reduced-motion: reduce){ *{ transition:none !important; animation:none !important; } }

/* header / breadcrumb / footer */
.app-header{ display:flex; align-items:center; gap:var(--s3); padding:var(--s2) 0; }
.brand-logo{ font-size:1.8rem; line-height:1; }
.brand-name{ font-weight:800; font-size:1.25rem; color:var(--text); }
.brand-tag{ color:var(--muted); font-size:.85rem; }
.breadcrumb{ color:var(--muted); font-size:.85rem; margin:0 0 var(--s2); }
.breadcrumb [aria-current]{ color:var(--text); font-weight:600; }
.app-footer{ color:var(--muted); font-size:.85rem; }
.app-footer b{ color:var(--text); }

/* content blocks */
.hero{ background:linear-gradient(135deg, rgba(167,139,250,.18), rgba(34,211,238,.10));
  border:1px solid var(--border); border-radius:var(--radius); padding:var(--s5); margin-bottom:var(--s3); }
.hero h1{ margin:0 0 var(--s2); font-size:2.4rem !important; color:var(--text); }
.hero-tagline{ font-size:1.15rem; color:var(--text); margin-bottom:var(--s2); }
.hero p{ color:var(--muted); max-width:760px; margin-bottom:var(--s3); }
.hero-stats{ display:flex; gap:var(--s4); flex-wrap:wrap; }
.hero-stats b{ display:block; font-size:1.3rem; color:var(--accent); }
.hero-stats span{ color:var(--muted); font-size:.85rem; }
.kpi-card, .info-card, .rec-card{ background:var(--card); border:1px solid var(--border);
  border-radius:var(--radius); box-shadow:var(--shadow); height:100%; }
.kpi-card{ padding:var(--s3); text-align:center; }
.kpi-value{ font-size:1.5rem; font-weight:800; color:var(--primary); }
.kpi-label{ font-size:.85rem; font-weight:600; color:var(--text); }
.kpi-sub{ font-size:.75rem; color:var(--muted); }
.info-card{ padding:var(--s3) var(--s4); }
.info-card h4{ margin-top:0; color:var(--accent); }
.rec-card{ padding:var(--s3); margin-bottom:var(--s2); }
.rec-title{ color:var(--accent); font-size:.85rem; font-weight:700; }
.rec-verdict{ font-weight:700; margin:var(--s1) 0; }
.rec-note{ font-size:.8rem; color:var(--muted); }
.disclaimer{ background:rgba(251,146,60,.10); border:1px solid rgba(251,146,60,.45);
  border-radius:var(--radius); padding:var(--s3) var(--s4); color:var(--text); font-size:.85rem; }
.section-note{ color:var(--muted); font-size:.92rem; margin-bottom:var(--s3); }
.empty-state{ border:1px dashed var(--border); border-radius:var(--radius); padding:var(--s4);
  text-align:center; color:var(--muted); }
.empty-state b{ color:var(--text); display:block; margin-bottom:var(--s1); }
@media (max-width:640px){ .hero{ padding:var(--s3); } .hero h1{ font-size:1.8rem !important; } }
</style>
"""


def apply_theme() -> None:
    """Apply the dark UI consistently, including Plotly charts."""
    import plotly.io as pio

    pio.templates.default = "plotly_dark"
    st.markdown(CSS, unsafe_allow_html=True)
