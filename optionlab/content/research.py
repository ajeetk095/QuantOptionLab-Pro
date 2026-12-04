"""Shared research results and page copy used by several views."""

# (value, label, sub-label) — baseline results from the original study
BASELINE_KPIS = [
    ("$3.46", "Heston ATM call", "ρ = −0.30 (Q5)"),
    ("$3.49", "Heston ATM call", "ρ = −0.70 (Q6)"),
    ("$5.10", "Merton ATM call", "λ = 0.75 (Q8)"),
    ("$2.56", "Up-and-in call", "B = K = $95 (Q14)"),
    ("$3.52", "Down-and-in put", "B = K = $65 (Q15)"),
    ("≈ $0.02", "Parity gap", "Put–call parity holds (Q11)"),
]

HIGHLIGHTS = [
    "Up-and-in call costs about 39% less than the vanilla call ($2.56 vs $4.19).",
    "Raising jump intensity λ from 0.25 to 0.75 lifts the Merton put from $6.52 to $9.52.",
    "Both engines satisfy put–call parity within Monte Carlo noise (gaps of $0.01–0.02).",
]

# (icon, title, description, page path)
FEATURES = [
    ("⚡", "Simulation", "Configure parameters, run Heston and Merton pricing, export results.", "views/simulation.py"),
    ("🔍", "AI Explainability", "Sensitivity, Greeks and what-if scenarios for the models.", "views/explainability.py"),
    ("📡", "Real-Time Data", "Market history and rolling volatility with demo fallback.", "views/market_data.py"),
    ("📄", "Research Report", "Full study, key results, conclusions and downloads.", "views/report.py"),
    ("🎓", "Learn", "How the models work, explained from first principles.", "views/learn.py"),
    ("🤖", "AI Assistant", "Ask questions about the model and the research findings.", "views/assistant.py"),
]
