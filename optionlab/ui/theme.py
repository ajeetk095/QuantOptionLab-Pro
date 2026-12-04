"""Design tokens and global CSS — one place defines spacing, colours, radius and shadows."""

import streamlit as st

CSS = """
<style>
:root{
  --primary:#6C5CE7; --accent:#00CEC9; --good:#00b894; --warn:#c0532f;
  --bg:#f7f7fb; --card:#ffffff; --text:#1e1e2f; --muted:#5b6472; --border:#dfe2ea;
  --radius:14px; --radius-sm:8px; --shadow:0 1px 3px rgba(20,20,40,.08);
  --s1:.25rem; --s2:.5rem; --s3:1rem; --s4:1.5rem; --s5:2rem;
}
@media (prefers-color-scheme: dark){
  :root{ --primary:#a29bfe; --bg:#0e1117; --card:#171d27; --text:#e8eaed; --muted:#a3acb9;
         --border:#2a3140; --warn:#ff9b7a; --shadow:0 1px 3px rgba(0,0,0,.4); }
}
[data-testid="stAppViewContainer"]{ background:var(--bg); }
.stApp header{ background:transparent; }
.block-container{ max-width:1200px; padding-top:var(--s3); padding-bottom:var(--s4); }
h1{ font-size:2rem !important; letter-spacing:-.3px; }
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
.hero{ background:linear-gradient(135deg, rgba(108,92,231,.14), rgba(0,206,201,.10));
  border:1px solid var(--border); border-radius:var(--radius); padding:var(--s5); margin-bottom:var(--s3); }
.hero h1{ margin:0 0 var(--s2); font-size:2.4rem !important; color:var(--text); }
.hero-tagline{ font-size:1.15rem; color:var(--text); margin-bottom:var(--s2); }
.hero p{ color:var(--muted); max-width:760px; margin-bottom:var(--s3); }
.hero-stats{ display:flex; gap:var(--s4); flex-wrap:wrap; }
.hero-stats b{ display:block; font-size:1.3rem; color:var(--primary); }
.hero-stats span{ color:var(--muted); font-size:.85rem; }
.kpi-card, .info-card, .rec-card{ background:var(--card); border:1px solid var(--border);
  border-radius:var(--radius); box-shadow:var(--shadow); height:100%; }
.kpi-card{ padding:var(--s3); text-align:center; }
.kpi-value{ font-size:1.5rem; font-weight:800; color:var(--primary); }
.kpi-label{ font-size:.85rem; font-weight:600; color:var(--text); }
.kpi-sub{ font-size:.75rem; color:var(--muted); }
.info-card{ padding:var(--s3) var(--s4); }
.info-card h4{ margin-top:0; color:var(--primary); }
.rec-card{ padding:var(--s3); margin-bottom:var(--s2); }
.rec-title{ color:var(--primary); font-size:.85rem; font-weight:700; }
.rec-verdict{ font-weight:700; margin:var(--s1) 0; }
.rec-note{ font-size:.8rem; color:var(--muted); }
.disclaimer{ background:rgba(225,112,85,.10); border:1px solid rgba(225,112,85,.45);
  border-radius:var(--radius); padding:var(--s3) var(--s4); color:var(--text); font-size:.85rem; }
.section-note{ color:var(--muted); font-size:.92rem; margin-bottom:var(--s3); }
.empty-state{ border:1px dashed var(--border); border-radius:var(--radius); padding:var(--s4);
  text-align:center; color:var(--muted); }
.empty-state b{ color:var(--text); display:block; margin-bottom:var(--s1); }
@media (max-width:640px){ .hero{ padding:var(--s3); } .hero h1{ font-size:1.8rem !important; } }
</style>
"""


def apply_theme() -> None:
    st.markdown(CSS, unsafe_allow_html=True)
