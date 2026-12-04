"""Compatibility route for the home-page About link.

The actual About & Contact page is maintained in 7_About_Developer.py. This
wrapper keeps the existing home-page page_link valid without duplicating that
page's implementation.
"""

import runpy
from pathlib import Path

about_page = Path(__file__).with_name("7_About_Developer.py")
runpy.run_path(str(about_page))
