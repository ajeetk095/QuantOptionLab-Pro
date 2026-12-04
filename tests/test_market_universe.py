"""Tests for the curated market ticker universes."""

from optionlab.services.market_universe import (
    GLOBAL_INDICES, GLOBAL_TOP_100, INDIA_INDICES, INDIA_TOP_100, MARKET_UNIVERSES,
)


def test_each_company_universe_has_100_unique_tickers():
    assert len(GLOBAL_TOP_100) == 100
    assert len(set(GLOBAL_TOP_100)) == 100
    assert len(INDIA_TOP_100) == 100
    assert len(set(INDIA_TOP_100)) == 100


def test_market_selectors_include_benchmarks_and_country_specific_symbols():
    assert all(ticker in MARKET_UNIVERSES["Global markets"] for ticker in GLOBAL_INDICES)
    assert all(ticker in MARKET_UNIVERSES["India"] for ticker in INDIA_INDICES)
    assert all(ticker.endswith(".NS") for ticker in INDIA_TOP_100)
