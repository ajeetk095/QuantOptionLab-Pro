"""UI smoke tests: the shell renders and a simulation can be run end to end."""

from pathlib import Path

from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]


def test_app_shell_and_home_render():
    at = AppTest.from_file(str(ROOT / "app.py"), default_timeout=60).run()
    assert not at.exception


def test_simulation_page_runs():
    at = AppTest.from_file(str(ROOT / "views" / "simulation.py"), default_timeout=120).run()
    assert not at.exception
    at.select_slider(key="sim_n").set_value(5_000)
    next(b for b in at.button if "Run" in b.label).click()
    at.run()
    assert not at.exception
    assert "sim_result" in at.session_state
