"""Central configuration: names, links, paths and shared copy (single source of truth)."""

from pathlib import Path

from optionlab import __version__

ROOT_DIR = Path(__file__).resolve().parents[1]
ASSETS_DIR = ROOT_DIR / "assets"

APP_NAME = "OptionLab Pro"
APP_ICON = "📈"
APP_TAGLINE = "Option pricing beyond Black-Scholes"
VERSION = __version__

AUTHOR = "Ajeet Kumar"
EMAIL = "ajeetk095@gmail.com"
LINKEDIN = "https://www.linkedin.com/in/ajeek095/"
GITHUB = "https://github.com/ajeetk095"

DISCLAIMER = (
    "For educational, research and demonstration purposes only. Nothing here is financial, "
    "investment, legal or professional advice, and quotes may be delayed. Consult a qualified "
    "professional before making financial decisions. The developer accepts no responsibility "
    "for actions taken based on this platform."
)
