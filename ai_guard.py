"""Manual generative-AI fallback prompt and numeric-claim guard.

The app creates the exact evidence packet and prompt. The user may paste a
response from an approved generative-AI system; code audits every number used.
"""

from __future__ import annotations

import re


NUMBER_PATTERN = re.compile(r"(?<![A-Za-z0-9])\$?\d[\d,]*(?:\.\d+)?(?:%|x|M)?")


def _normal(number: str) -> str:
    return number.replace("$", "").replace(",", "").rstrip("%xM")


def evidence_packet(state: dict, portfolio: dict | None) -> str:
    row = state["row"]
    def money(value):
        return "not found" if value is None else f"${value:,}M"

    def ratio(value, digits):
        return "not known" if value is None else f"{value:.{digits}f}x"

    lines = [
        f"Fiscal year end: {state['fiscal_year_end']}",
        f"Net income: {money(row['net_income'])} [{row['net_income_tag']}]",
        f"Operating cash flow: {money(row['operating_cash_flow'])} [{row['operating_cash_flow_tag']}]",
        f"Capital spending: {money(row['capital_spending'])} [{row['capital_spending_tag']}]",
        f"Owner earnings: {money(state['owner_earnings'])} [computed OCF - capex]",
        f"Cash conversion: {ratio(state['cash_conversion'], 3)} [computed OCF / net income]",
        f"Three-year owner-earnings median: {money(state['owner_earnings_median'])}",
        f"Current ratio: {ratio(state['current_ratio'], 2)}",
        f"Liabilities/equity: {ratio(state['liabilities_to_equity'], 2)}",
        f"Cash-quality state: {state['cash_state']}",
        f"Leverage state: {state['leverage_state']}",
        f"AAPL maximum: {state['aapl_cap']:.0%}",
        f"Permitted action label: {'DEFER' if portfolio is None else state['action']}",
    ]
    if portfolio is None:
        lines.append("Portfolio result: No feasible portfolio meets the current stated constraints.")
    else:
        lines.extend([
            f"Portfolio historical net-return estimate: {portfolio['net_return']:.2%}",
            f"Portfolio annualized volatility: {portfolio['volatility']:.2%}",
            "Portfolio weights: " + ", ".join(f"{ticker} {weight:.0%}" for ticker, weight in portfolio["weights"].items()),
        ])
    return "\n".join(lines)


def build_prompt(packet: str) -> str:
    return (
        "Write a 90- to 130-word committee explanation using ONLY the evidence packet below. "
        "Do not add a number, price, forecast, or recommendation label that is not printed. "
        "Explain the cash-quality and leverage tension, then use exactly the permitted action label.\n\n"
        "EVIDENCE PACKET\n" + packet
    )


def audit_numbers(memo: str, packet: str) -> list[str]:
    """Return numeric tokens in memo that are absent from the printed evidence packet."""
    allowed = {_normal(token) for token in NUMBER_PATTERN.findall(packet)}
    unsupported = []
    for token in NUMBER_PATTERN.findall(memo):
        if _normal(token) not in allowed and token not in unsupported:
            unsupported.append(token)
    return unsupported
