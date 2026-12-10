import pytest


@pytest.fixture(autouse=True)
def _reset_board_health():
    """Board pauses are process-wide; keep one test's blocked request from pausing boards in another."""
    from hunter.job_sources import BOARD_HEALTH
    BOARD_HEALTH.paused_until.clear()
    BOARD_HEALTH.empty_strikes.clear()
    yield


@pytest.fixture(autouse=True)
def _no_live_keyed_sources(monkeypatch):
    """config.py loads the developer's .env, which may hold a real JOOBLE_API_KEY. Without
    this, any test that runs scrape_location would call the live Jooble API and get real
    postings mixed into its results. Tests that need the key set a fake one themselves."""
    monkeypatch.delenv("JOOBLE_API_KEY", raising=False)
    yield
