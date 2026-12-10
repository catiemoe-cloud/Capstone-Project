"""Constrained portfolio calculations for the Apple Cash-to-Conviction Gate.

Adapted from the student's Project 2 transparent grid-search approach. The
additional AAPL constraint is intentionally explicit: a cash-quality state
sets the highest AAPL weight the portfolio can request.
"""

from __future__ import annotations

import csv
import math
from pathlib import Path


TICKERS = ("BIL", "IEF", "LQD", "ACWI", "AAPL")
STATE_CAPS = {"Green": 0.10, "Amber": 0.05, "Red / Not known": 0.00}


def load_prices(path: str | Path):
    with open(path, newline="") as source:
        rows = list(csv.DictReader(source))
    if not rows or tuple(rows[0]) != ("Month", *TICKERS):
        raise ValueError("Price CSV must have Month, BIL, IEF, LQD, ACWI, and AAPL columns in that order.")
    parsed = []
    for row in rows:
        try:
            values = {ticker: float(row[ticker]) for ticker in TICKERS}
        except (KeyError, TypeError, ValueError) as error:
            raise ValueError("Every price must be numeric.") from error
        if any(value <= 0 for value in values.values()):
            raise ValueError("Every adjusted-close price must be positive.")
        parsed.append((row["Month"], values))
    if len(parsed) < 37:
        raise ValueError("At least 37 monthly prices are required for the 36-month view.")
    return parsed


def estimate_from_prices(path: str | Path, last_36_months: bool = False):
    prices = load_prices(path)
    returns = {ticker: [] for ticker in TICKERS}
    for index in range(1, len(prices)):
        for ticker in TICKERS:
            returns[ticker].append(prices[index][1][ticker] / prices[index - 1][1][ticker] - 1.0)
    if last_36_months:
        returns = {ticker: values[-36:] for ticker, values in returns.items()}
    periods = len(next(iter(returns.values())))
    means = {ticker: sum(values) / periods for ticker, values in returns.items()}
    stdevs = {
        ticker: math.sqrt(sum((value - means[ticker]) ** 2 for value in values) / (periods - 1))
        for ticker, values in returns.items()
    }
    correlations = {ticker: {} for ticker in TICKERS}
    for left in TICKERS:
        for right in TICKERS:
            if left == right:
                correlations[left][right] = 1.0
            else:
                covariance = sum(
                    (a - means[left]) * (b - means[right])
                    for a, b in zip(returns[left], returns[right])
                ) / (periods - 1)
                correlations[left][right] = covariance / (stdevs[left] * stdevs[right])
    sleeves = {
        ticker: {"expected_return": means[ticker] * 12, "volatility": stdevs[ticker] * math.sqrt(12)}
        for ticker in TICKERS
    }
    return {
        "sleeves": sleeves,
        "correlations": correlations,
        "months_used": periods,
        "first_month": prices[-periods - 1][0],
        "last_month": prices[-1][0],
    }


def _portfolio_return(weights, sleeves):
    return sum(weights[ticker] * sleeves[ticker]["expected_return"] for ticker in TICKERS)


def _portfolio_volatility(weights, sleeves, correlations):
    variance = sum(
        weights[left]
        * weights[right]
        * correlations[left][right]
        * sleeves[left]["volatility"]
        * sleeves[right]["volatility"]
        for left in TICKERS
        for right in TICKERS
    )
    return math.sqrt(max(variance, 0.0))


def evaluate_portfolio(weights, estimates, objective, minimum_bil, maximum_sleeve, aapl_cap, annual_cost):
    sleeves = estimates["sleeves"]
    gross_return = _portfolio_return(weights, sleeves)
    net_return = gross_return - annual_cost
    checks = {
        "Weights sum to 100%": abs(sum(weights.values()) - 1.0) < 1e-9,
        "Long-only": min(weights.values()) >= -1e-9,
        f"Historical net-return estimate at least {objective:.1%}": net_return >= objective - 1e-9,
        f"BIL at least {minimum_bil:.0%}": weights["BIL"] >= minimum_bil - 1e-9,
        f"No sleeve above {maximum_sleeve:.0%}": max(weights.values()) <= maximum_sleeve + 1e-9,
        f"AAPL at or below cash-quality cap ({aapl_cap:.0%})": weights["AAPL"] <= aapl_cap + 1e-9,
    }
    return {
        "weights": weights,
        "gross_return": gross_return,
        "net_return": net_return,
        "annual_cost": annual_cost,
        "volatility": _portfolio_volatility(weights, sleeves, estimates["correlations"]),
        "checks": checks,
        "verdict": "PASS" if all(checks.values()) else "FAIL",
    }


def search_constrained_mix(estimates, objective=0.065, minimum_bil=0.10, maximum_sleeve=0.70, aapl_request=0.0, aapl_cap=0.0, annual_cost=0.0, step=0.05):
    """Find the lowest-volatility portfolio with an exact requested AAPL sleeve.

    AAPL request must be no greater than the corporate state cap. ``None`` is a
    legitimate no-feasible-portfolio output and callers must display it safely.
    """
    if aapl_request < -1e-9 or aapl_request > aapl_cap + 1e-9:
        raise ValueError("Requested AAPL allocation exceeds the cash-quality cap.")
    units = round(1 / step)
    requested_units = round(aapl_request / step)
    if abs(requested_units * step - aapl_request) > 1e-9:
        raise ValueError("Requested AAPL allocation must align with the allocation step.")
    best = None
    other_tickers = ("BIL", "IEF", "LQD", "ACWI")

    def search(index, remaining, partial):
        nonlocal best
        if index == len(other_tickers) - 1:
            weights = dict(partial)
            weights[other_tickers[index]] = remaining * step
            weights["AAPL"] = requested_units * step
            if max(weights.values()) > maximum_sleeve + 1e-9:
                return
            result = evaluate_portfolio(
                weights, estimates, objective, minimum_bil, maximum_sleeve, aapl_cap, annual_cost
            )
            if result["verdict"] != "PASS":
                return
            if best is None or result["volatility"] < best["volatility"]:
                best = result
            return
        ticker = other_tickers[index]
        for allocation in range(remaining + 1):
            weight = allocation * step
            if weight <= maximum_sleeve + 1e-9:
                partial[ticker] = weight
                search(index + 1, remaining - allocation, partial)

    search(0, units - requested_units, {})
    return best


def largest_weight_shift(base, stressed):
    if base is None or stressed is None:
        return None, None
    ticker = max(TICKERS, key=lambda name: abs(stressed["weights"][name] - base["weights"][name]))
    return ticker, stressed["weights"][ticker] - base["weights"][ticker]


def cost_feasibility_breakpoint(
    estimates,
    aapl_cap,
    objective=0.065,
    minimum_bil=0.10,
    maximum_sleeve=0.70,
    step=0.05,
    max_cost_bps=500,
    cost_step_bps=25,
):
    """Return the last feasible and first infeasible cost on a disclosed grid.

    The requested AAPL allocation equals the cap for each run, so this is the
    same corporate-to-portfolio handoff used by the main decision.  A missing
    first-infeasible value means the search remained feasible through the
    declared grid; it is not an assertion about costs beyond that range.
    """
    scenarios = []
    for cost_bps in range(0, max_cost_bps + cost_step_bps, cost_step_bps):
        portfolio = search_constrained_mix(
            estimates,
            objective=objective,
            minimum_bil=minimum_bil,
            maximum_sleeve=maximum_sleeve,
            aapl_request=aapl_cap,
            aapl_cap=aapl_cap,
            annual_cost=cost_bps / 10_000,
            step=step,
        )
        scenarios.append({"cost_bps": cost_bps, "portfolio": portfolio})
    feasible = [scenario for scenario in scenarios if scenario["portfolio"] is not None]
    infeasible = [scenario for scenario in scenarios if scenario["portfolio"] is None]
    return {
        "scenarios": scenarios,
        "last_feasible": feasible[-1] if feasible else None,
        "first_infeasible": infeasible[0] if infeasible else None,
        "grid_step_bps": cost_step_bps,
        "max_cost_bps": max_cost_bps,
    }


def state_cost_sensitivity(
    estimates,
    objective=0.065,
    minimum_bil=0.10,
    maximum_sleeve=0.70,
    step=0.05,
    cost_bps_values=(0, 100, 200, 300, 400, 425, 500),
):
    """Evaluate disclosed design-state caps over a fixed cost grid.

    These are sensitivity scenarios, not claims that Apple has each state.
    They show how the portfolio search behaves if the filing gate permits a
    10%, 5%, or 0% standalone AAPL sleeve.
    """
    rows = []
    for state_name, aapl_cap in STATE_CAPS.items():
        for cost_bps in cost_bps_values:
            portfolio = search_constrained_mix(
                estimates,
                objective=objective,
                minimum_bil=minimum_bil,
                maximum_sleeve=maximum_sleeve,
                aapl_request=aapl_cap,
                aapl_cap=aapl_cap,
                annual_cost=cost_bps / 10_000,
                step=step,
            )
            rows.append({
                "state": state_name,
                "aapl_cap": aapl_cap,
                "cost_bps": cost_bps,
                "portfolio": portfolio,
            })
    return rows
