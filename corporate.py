"""Apple 10-K cash-quality state and leverage-review calculations.

This module deliberately uses a retained SEC EDGAR data snapshot rather than
estimating missing filing facts. Values are USD millions unless noted.
"""

from __future__ import annotations

import json
import statistics
from pathlib import Path


DATA_FILE = Path(__file__).parent / "data" / "aapl_10k_facts.json"
CASH_CONVERSION_GREEN = 1.00
CASH_CONVERSION_RED = 0.95
LEVERAGE_REVIEW = 2.00
CAP_BY_STATE = {"Green": 0.10, "Amber": 0.05, "Red": 0.00, "Not known": 0.00}


def load_facts(path: Path = DATA_FILE) -> dict:
    """Return the retained EDGAR snapshot with rows sorted by fiscal year end."""
    with path.open() as source:
        facts = json.load(source)
    facts["rows"] = sorted(facts["rows"], key=lambda row: row["fiscal_year_end"])
    return facts


def _ratio(numerator, denominator):
    if numerator is None or denominator is None or denominator <= 0:
        return None
    return numerator / denominator


def _owner_earnings(row):
    operating_cash_flow = row.get("operating_cash_flow")
    capital_spending = row.get("capital_spending")
    if operating_cash_flow is None or capital_spending is None:
        return None
    return operating_cash_flow - capital_spending


def _cash_conversion(row):
    return _ratio(row.get("operating_cash_flow"), row.get("net_income"))


def _three_year_median(rows, index):
    if index < 2:
        return None
    values = [_owner_earnings(item) for item in rows[index - 2 : index + 1]]
    if any(value is None for value in values):
        return None
    return statistics.median(values)


def _two_consecutive_owner_earnings_below_median(rows, index):
    """Check rolling three-year owner-earnings medians without estimating data."""
    if index < 3:
        return False
    latest = _owner_earnings(rows[index])
    previous = _owner_earnings(rows[index - 1])
    latest_median = _three_year_median(rows, index)
    previous_median = _three_year_median(rows, index - 1)
    if None in (latest, previous, latest_median, previous_median):
        return False
    return latest < latest_median and previous < previous_median


def corporate_state(fiscal_year_end: str, facts: dict | None = None) -> dict:
    """Return cash-quality and leverage states for one fiscal-year-end.

    The state is a design rule, not a filing fact. All calculations are visible
    in the returned packet so the UI and AI guard can audit them.
    """
    facts = load_facts() if facts is None else facts
    rows = facts["rows"]
    try:
        index = next(i for i, row in enumerate(rows) if row["fiscal_year_end"] == fiscal_year_end)
    except StopIteration as error:
        raise ValueError(f"Fiscal year {fiscal_year_end} is not in the retained filing snapshot.") from error

    row = rows[index]
    owner_earnings = _owner_earnings(row)
    cash_conversion = _cash_conversion(row)
    owner_earnings_median = _three_year_median(rows, index)
    required = (row.get("net_income"), row.get("operating_cash_flow"), row.get("capital_spending"))

    if None in required or cash_conversion is None or owner_earnings is None or owner_earnings_median is None:
        cash_state = "Not known"
    elif cash_conversion < CASH_CONVERSION_RED or _two_consecutive_owner_earnings_below_median(rows, index):
        cash_state = "Red"
    elif cash_conversion >= CASH_CONVERSION_GREEN and owner_earnings >= owner_earnings_median:
        cash_state = "Green"
    else:
        cash_state = "Amber"

    current_ratio = _ratio(row.get("assets_current"), row.get("liabilities_current"))
    liabilities_to_equity = _ratio(row.get("liabilities"), row.get("equity"))
    leverage_state = (
        "Not known"
        if liabilities_to_equity is None
        else "Review" if liabilities_to_equity > LEVERAGE_REVIEW else "Clear"
    )
    aapl_cap = CAP_BY_STATE[cash_state]

    if cash_state in {"Red", "Not known"}:
        action = "DEFER"
    elif cash_state == "Amber" or leverage_state == "Review":
        action = "COMMITTEE REVIEW"
    else:
        action = "PILOT CANDIDATE"

    return {
        "company": facts["company"],
        "ticker": facts["ticker"],
        "source": facts["source"],
        "downloaded_on": facts["downloaded_on"],
        "selection_rule": facts["selection_rule"],
        "fiscal_year_end": fiscal_year_end,
        "row": row,
        "cash_conversion": cash_conversion,
        "owner_earnings": owner_earnings,
        "owner_earnings_median": owner_earnings_median,
        "cash_state": cash_state,
        "current_ratio": current_ratio,
        "liabilities_to_equity": liabilities_to_equity,
        "leverage_state": leverage_state,
        "aapl_cap": aapl_cap,
        "action": action,
    }


def missing_input_probe(fiscal_year_end: str, facts: dict | None = None) -> dict:
    """Return the required fail-safe result after removing one required fact.

    This function is a test probe only. It never alters the retained source data.
    """
    facts = load_facts() if facts is None else facts
    copied = {**facts, "rows": [dict(row) for row in facts["rows"]]}
    target = next(row for row in copied["rows"] if row["fiscal_year_end"] == fiscal_year_end)
    target["operating_cash_flow"] = None
    return corporate_state(fiscal_year_end, copied)
