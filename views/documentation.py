"""📚 Documentation — installation, structure, usage, deployment, FAQ, troubleshooting."""

import streamlit as st


st.title("📚 Documentation")

# Streamlit's tabs API expects one sequence of labels, not positional labels.
tab1, tab2, tab3, tab4 = st.tabs([
    "🚀 Installation & Usage", "📁 Project Structure", "☁️ Deployment", "❓ FAQ & Troubleshooting"
])

with tab1:
    st.markdown("### Installation")
    st.code(
        "git clone <your-repo-url>\n"
        "cd optionlab-pro\n"
        "python -m venv .venv && source .venv/bin/activate   # Windows: .venv\\Scripts\\activate\n"
        "pip install -r requirements.txt\n"
        "streamlit run app.py",
        language="bash",
    )
    st.markdown("### Requirements\n"
                "Python 3.10+, pip packages pinned in `requirements.txt` "
                "(streamlit, numpy, pandas, plotly, altair, matplotlib, pytest).")
    st.markdown("### Usage")
    st.markdown(
        "- **Home** — overview dashboard with key metrics, recent activity and insights.\n"
        "- **Simulation** — configure parameters on the page, validate, run and export pricing results.\n"
        "- **AI Explainability** — tornado sensitivity, Greeks profiles, correlation impact, what-if scenarios.\n"
        "- **Real-Time Data** — live prices & rolling volatility from free APIs (demo fallback built in).\n"
        "- **Learn / Report / Presentation / Assistant / Contact / Docs** — education and resources.\n\n"
        "Model details: Heston Euler scheme with reflected variance; Merton compound-Poisson jumps; "
        "central finite-difference Greeks; CRR binomial American call; path max/min barrier monitoring. "
        "No external API keys are required anywhere in the app."
    )

with tab2:
    st.code(
        """optionlab-pro/
├── app.py                      # Entry point: global header, navigation, footer
├── .streamlit/config.toml      # Streamlit theme & server config
├── optionlab/                  # Application package
│   ├── config.py               # Names, links, paths, disclaimer
│   ├── core/pricing.py         # Heston / Merton / Greeks / barriers engine
│   ├── services/               # market_data.py, live_engine.py
│   ├── content/research.py     # Shared research results & copy
│   └── ui/                     # theme.py, layout.py, components.py, state.py
├── views/                      # One module per page
│   ├── home.py  simulation.py  explainability.py  market_data.py
│   ├── learn.py  assistant.py  report.py  presentation.py
│   └── documentation.py  about.py  legal.py
├── assets/                     # reports/ and presentation/ (PDF, PPTX)
├── docs/                       # deployment.md, assignment brief
├── notebooks/                  # original research notebook
├── scripts/make_ppt.py · tests/
└── requirements.txt · runtime.txt · Dockerfile · Procfile · README.md""",
        language="text",
    )

with tab3:
    st.markdown("Full step-by-step guides (GitHub, Streamlit Cloud, Hugging Face Spaces, Railway, "
                "Render, Docker) live in **[docs/deployment.md](docs/deployment.md)** and on the "
                "deployment page of the README. Quick start with Docker:")
    st.code("docker build -t optionlab-pro .\ndocker run -p 8501:8501 optionlab-pro", language="bash")

with tab4:
    st.markdown("### FAQs")
    st.markdown(
        "- **Do I need API keys?** No — market data uses free, key-less endpoints with a demo fallback.\n"
        "- **Why do prices differ slightly between runs?** Monte Carlo randomness; increase paths or fix the seed.\n"
        "- **Which model should I trust more?** Neither globally — Heston captures vol-of-vol/skew, "
        "Merton captures crash risk. Compare both (that's the point of the app).\n"
    )
    st.markdown("### Troubleshooting")
    st.markdown(
        "- **Port already in use** → `streamlit run app.py --server.port 8502`.\n"
        "- **Live data page shows Demo Mode** → the sandbox/network blocks the API; results fall back to study parameters.\n"
        "- **Slow simulations** → reduce Monte Carlo paths in the Simulation configuration panel (10,000 is usually plenty for demos).\n"
        "- **Plotly charts not rendering** → update plotly: `pip install -U plotly`."
    )
