"""Direct tests for source-backed corporate logic and shared-input safeguards."""

from corporate import corporate_state, load_facts, missing_input_probe
from portfolio_capstone import (
    cost_feasibility_breakpoint,
    estimate_from_prices,
    search_constrained_mix,
    state_cost_sensitivity,
)


FACTS = load_facts()
PRICE_FILE = "data/prices.csv"


def test_fy2026_filing_calculation():
    state = corporate_state("2026-09-26", FACTS)
    assert state["owner_earnings"] == 136_056
    assert round(state["cash_conversion"], 3) == 1.098
    assert state["cash_state"] == "Green"
    assert state["aapl_cap"] == 0.10
    assert round(state["liabilities_to_equity"], 2) == 2.61


def test_fy2025_changes_the_handoff_without_becoming_red():
    state = corporate_state("2025-09-27", FACTS)
    assert state["cash_state"] == "Amber"
    assert state["aapl_cap"] == 0.05


def test_missing_filing_fact_fails_safe():
    state = missing_input_probe("2026-09-26", FACTS)
    assert state["cash_state"] == "Not known"
    assert state["aapl_cap"] == 0.0
    assert state["action"] == "DEFER"


def test_aapl_cap_is_enforced_in_portfolio_search():
    state = corporate_state("2026-09-26", FACTS)
    estimates = estimate_from_prices(PRICE_FILE)
    result = search_constrained_mix(estimates, aapl_request=state["aapl_cap"], aapl_cap=state["aapl_cap"])
    assert result is not None
    assert result["weights"]["AAPL"] <= state["aapl_cap"]
    assert result["verdict"] == "PASS"


def test_green_cash_quality_does_not_override_leverage_review():
    """Cross-component contradiction: cash quality permits a cap, leverage still requires review."""
    state = corporate_state("2026-09-26", FACTS)
    estimates = estimate_from_prices(PRICE_FILE)
    result = search_constrained_mix(
        estimates, aapl_request=state["aapl_cap"], aapl_cap=state["aapl_cap"]
    )
    assert state["cash_state"] == "Green"
    assert state["leverage_state"] == "Review"
    assert state["action"] == "COMMITTEE REVIEW"
    assert result is not None
    assert result["weights"]["AAPL"] == 0.10


def test_green_aapl_permission_range_endpoints_are_feasible():
    state = corporate_state("2026-09-26", FACTS)
    estimates = estimate_from_prices(PRICE_FILE)
    for requested_aapl in (0.0, state["aapl_cap"]):
        result = search_constrained_mix(
            estimates, aapl_request=requested_aapl, aapl_cap=state["aapl_cap"]
        )
        assert result is not None
        assert result["verdict"] == "PASS"


def test_no_feasible_result_is_returned_not_raised():
    state = corporate_state("2026-09-26", FACTS)
    estimates = estimate_from_prices(PRICE_FILE)
    result = search_constrained_mix(
        estimates, aapl_request=state["aapl_cap"], aapl_cap=state["aapl_cap"], annual_cost=0.05
    )
    assert result is None


def test_cost_breakpoint_is_reproducible_on_the_disclosed_grid():
    state = corporate_state("2026-09-26", FACTS)
    estimates = estimate_from_prices(PRICE_FILE)
    breakpoint = cost_feasibility_breakpoint(estimates, state["aapl_cap"])
    assert breakpoint["last_feasible"]["cost_bps"] == 400
    assert breakpoint["last_feasible"]["portfolio"] is not None
    assert breakpoint["first_infeasible"]["cost_bps"] == 425
    assert breakpoint["first_infeasible"]["portfolio"] is None


def test_state_cost_sensitivity_respects_each_disclosed_cap():
    estimates = estimate_from_prices(PRICE_FILE)
    rows = state_cost_sensitivity(estimates)
    assert len(rows) == 21
    for row in rows:
        result = row["portfolio"]
        if result is not None:
            assert result["weights"]["AAPL"] <= row["aapl_cap"]
    green_425 = next(row for row in rows if row["state"] == "Green" and row["cost_bps"] == 425)
    assert green_425["portfolio"] is None


if __name__ == "__main__":
    tests = sorted(name for name in globals() if name.startswith("test_"))
    for name in tests:
        globals()[name]()
        print(f"{name}: PASS")
    print(f"{len(tests)} tests passed.")
