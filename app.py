"""Streamlit committee dashboard for the Apple Cash-to-Conviction Gate."""

from __future__ import annotations

from pathlib import Path

import streamlit as st

from ai_guard import audit_numbers, build_prompt, evidence_packet
from corporate import corporate_state, load_facts, missing_input_probe
from portfolio_capstone import (
    cost_feasibility_breakpoint,
    estimate_from_prices,
    largest_weight_shift,
    search_constrained_mix,
    state_cost_sensitivity,
)


ROOT = Path(__file__).parent
PRICE_FILE = ROOT / "data" / "prices.csv"
OBJECTIVE = 0.065
MINIMUM_BIL = 0.10
MAXIMUM_SLEEVE = 0.70
STEP = 0.05


def percent(value, digits=2):
    return "not known" if value is None else f"{value:.{digits}%}"


def money(value):
    return "not found" if value is None else f"${value:,.0f}M"


def ratio(value, digits=2):
    return "not known" if value is None else f"{value:.{digits}f}x"


def run_portfolio(state, last_36_months, annual_cost):
    estimates = estimate_from_prices(PRICE_FILE, last_36_months=last_36_months)
    result = search_constrained_mix(
        estimates,
        objective=OBJECTIVE,
        minimum_bil=MINIMUM_BIL,
        maximum_sleeve=MAXIMUM_SLEEVE,
        aapl_request=state["aapl_cap"],
        aapl_cap=state["aapl_cap"],
        annual_cost=annual_cost,
        step=STEP,
    )
    return estimates, result


def system_verdict(state, portfolio, window_shift):
    if state["cash_state"] in {"Not known", "Red"}:
        return "DEFER", "The 10-K cash-quality gate does not allow a positive AAPL candidate allocation."
    if portfolio is None:
        return "DEFER", "No portfolio meets the stated historical net-return, liquidity, and cap constraints."
    reasons = []
    if state["leverage_state"] == "Review":
        reasons.append("the leverage screen requires review")
    if state["cash_state"] == "Amber":
        reasons.append("the cash-quality state is Amber")
    if window_shift is not None and abs(window_shift[1]) >= 0.25:
        reasons.append("the window stress moves a sleeve by at least 25 percentage points")
    if reasons:
        return "APPROVE FOR MONITORED PILOT", "; ".join(reasons).capitalize() + "."
    return "APPROVE FOR MONITORED PILOT", "The current filing gate and stated portfolio checks pass."


def investment_action(state, portfolio):
    """Return the final action after both corporate and investment checks."""
    if portfolio is None:
        return "DEFER"
    return state["action"]


def output_markdown(state, estimates, portfolio, stress_estimates, stress_portfolio, breakpoint, verdict, reason):
    row = state["row"]
    lines = [
        "# Apple Cash-to-Conviction Gate — Visible Executed Output",
        "",
        "Built with Codex for coding, research organization, and debugging; the analysis and decision are mine. Education, not investment advice.",
        "",
        f"## Filing selection\n\n- Fiscal year end: {state['fiscal_year_end']}\n- SEC source: {state['source']}\n- Snapshot downloaded: {state['downloaded_on']}\n- Selection rule: {state['selection_rule']}",
        "",
        "## Corporate gate",
        "",
        f"- Net income: {money(row['net_income'])} [{row['net_income_tag']}]",
        f"- Operating cash flow: {money(row['operating_cash_flow'])} [{row['operating_cash_flow_tag']}]",
        f"- Capital spending: {money(row['capital_spending'])} [{row['capital_spending_tag']}]",
        f"- Owner earnings: {money(state['owner_earnings'])} [operating cash flow - capital spending]",
        f"- Cash conversion: {ratio(state['cash_conversion'], 3)} [operating cash flow / net income]",
        f"- Cash-quality state: {state['cash_state']}",
        f"- Liabilities/equity: {ratio(state['liabilities_to_equity'])}; leverage state: {state['leverage_state']}",
        f"- AAPL maximum candidate allocation: {state['aapl_cap']:.0%}",
        "",
        "## Investment result",
        "",
        f"- Historical monthly-return window: {estimates['months_used']} observations, {estimates['first_month']} through {estimates['last_month']}",
    ]
    if portfolio is None:
        lines.append("- Result: No feasible portfolio under the current constraints.")
    else:
        lines.extend([
            f"- Historical net-return estimate: {percent(portfolio['net_return'])}",
            f"- Annualized volatility: {percent(portfolio['volatility'])}",
            "- Weights: " + ", ".join(f"{ticker} {weight:.0%}" for ticker, weight in portfolio["weights"].items()),
            "- Mandate checks: " + "; ".join(f"{label}: {'PASS' if passed else 'FAIL'}" for label, passed in portfolio["checks"].items()),
        ])
    lines.extend(["", "## Window stress", "", f"- Latest-36-month window: {stress_estimates['first_month']} through {stress_estimates['last_month']}"])
    if stress_portfolio is None:
        lines.append("- Result: No feasible portfolio under the current constraints.")
    else:
        lines.append("- Weights: " + ", ".join(f"{ticker} {weight:.0%}" for ticker, weight in stress_portfolio["weights"].items()))
    lines.extend(["", "## Cost breakpoint"])
    if breakpoint["last_feasible"] is None:
        lines.append("- No feasible portfolio exists at 0 basis points under the selected state and window.")
    else:
        lines.append(
            f"- Last feasible annual cost on the {breakpoint['grid_step_bps']}-bp grid: "
            f"{breakpoint['last_feasible']['cost_bps']} bps."
        )
    if breakpoint["first_infeasible"] is None:
        lines.append(f"- Still feasible through {breakpoint['max_cost_bps']} bps on the disclosed grid.")
    else:
        lines.append(
            f"- First infeasible annual cost on the same grid: {breakpoint['first_infeasible']['cost_bps']} bps."
        )
    lines.extend([
        "", "## Committee result", "",
        f"- Investment action: {investment_action(state, portfolio)}",
        f"- System verdict: {verdict}",
        f"- Reason: {reason}",
    ])
    return "\n".join(lines) + "\n"


st.set_page_config(page_title="Apple Cash-to-Conviction Gate", page_icon="🍎", layout="wide")
st.markdown(
    """<style>
    .block-container {max-width: 1400px; padding-top: 2rem; padding-bottom: 3rem;}
    .hero {padding: 1.6rem 1.8rem; border-radius: 18px; background: linear-gradient(120deg,#102a43,#194d66); color:white; margin-bottom:1.2rem;}
    .hero h1 {color:white; margin:0 0 .4rem 0;}
    .caption {color:#d9e9f1; margin:0;}
    div[data-testid="stMetric"] {background:#f7fafc; border:1px solid #e2e8f0; border-radius:12px; padding:.75rem;}
    </style>""",
    unsafe_allow_html=True,
)

facts = load_facts()
eligible_years = [row["fiscal_year_end"] for row in facts["rows"][2:]]

with st.sidebar:
    st.header("Decision controls")
    fiscal_year = st.selectbox("10-K fiscal year end", eligible_years, index=len(eligible_years) - 1)
    view = st.radio("Return-estimation window", ("All available monthly returns", "Latest 36 monthly returns"))
    annual_cost_bps = st.number_input("Annual portfolio cost (basis points)", min_value=0, max_value=500, value=0, step=25)
    st.caption("Costs are an explicit annual drag on the historical gross-return estimate.")
    probe = st.checkbox("Run missing-operating-cash-flow fail-safe probe", value=False)
    st.divider()
    st.subheader("Mandate and horizon")
    st.caption("Committee horizon: 3–5 years, reviewed quarterly. Historical return target: 6.5% annually; BIL minimum: 10% for liquidity; individual-sleeve maximum: 70% to avoid concentration. These are documented design constraints, not filing facts.")

state = missing_input_probe(fiscal_year, facts) if probe else corporate_state(fiscal_year, facts)
annual_cost = annual_cost_bps / 10_000
last_36 = view == "Latest 36 monthly returns"
estimates, portfolio = run_portfolio(state, last_36, annual_cost)
base_estimates, base_portfolio = run_portfolio(state, False, annual_cost)
stress_estimates, stress_portfolio = run_portfolio(state, True, annual_cost)
shift = largest_weight_shift(base_portfolio, stress_portfolio)
breakpoint = cost_feasibility_breakpoint(
    estimates,
    state["aapl_cap"],
    objective=OBJECTIVE,
    minimum_bil=MINIMUM_BIL,
    maximum_sleeve=MAXIMUM_SLEEVE,
    step=STEP,
)
sensitivity_rows = state_cost_sensitivity(
    estimates,
    objective=OBJECTIVE,
    minimum_bil=MINIMUM_BIL,
    maximum_sleeve=MAXIMUM_SLEEVE,
    step=STEP,
)
verdict, reason = system_verdict(state, portfolio, shift)
action = investment_action(state, portfolio)

st.markdown(
    """<div class="hero"><h1>Apple Cash-to-Conviction Gate</h1>
    <p class="caption">A filing-based corporate gate connected to a constrained cautious-growth portfolio.</p>
    <p class="caption">Built with Codex (GPT-5.6-Terra medium) for coding, research organization, and debugging; the analysis and decision are mine. Education, not investment advice.</p></div>""",
    unsafe_allow_html=True,
)

st.subheader("Committee decision")
left, middle, right, fourth = st.columns(4)
left.metric("System verdict", verdict)
middle.metric("Investment action", action)
right.metric("Cash-quality state", state["cash_state"])
fourth.metric("AAPL maximum", percent(state["aapl_cap"], 0))
st.info(reason)

if probe:
    st.warning("Test probe active: operating cash flow was removed in memory only. The retained SEC data file is unchanged.")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "Portfolio decision", "Apple 10-K evidence", "Stress and validation", "AI memo guard", "Data card and audit trail"
])

with tab1:
    st.subheader("Selected constrained portfolio")
    st.caption(f"{estimates['months_used']} monthly returns from {estimates['first_month']} through {estimates['last_month']}; annual cost: {annual_cost_bps} bps.")
    if portfolio is None:
        st.error("No feasible portfolio meets the current historical net-return target, BIL floor, sleeve limits, requested AAPL sleeve, and cost. The app deliberately returns a decision result instead of failing.")
    else:
        metrics = st.columns(3)
        metrics[0].metric("Historical net-return estimate", percent(portfolio["net_return"]))
        metrics[1].metric("Annualized volatility", percent(portfolio["volatility"]))
        metrics[2].metric("Allocation step", "5 points")
        weights_table = [{"Sleeve": ticker, "Weight": percent(weight, 0)} for ticker, weight in portfolio["weights"].items()]
        st.bar_chart({"Weight": portfolio["weights"]})
        st.dataframe(weights_table, hide_index=True, width="stretch")
        checks = [{"Check": label, "Result": "PASS" if passed else "FAIL"} for label, passed in portfolio["checks"].items()]
        st.dataframe(checks, hide_index=True, width="stretch")
        st.caption("AAPL is requested at the full cap allowed by the corporate state, making the handoff material and visible. A positive cap does not guarantee that a committee should trade.")
        st.warning("The 10% AAPL limit is a standalone sleeve cap, not a complete look-through issuer-exposure cap: ACWI can itself hold Apple. The app does not estimate ACWI's current Apple constituent weight, so the committee must treat this as an intentional active Apple tilt and obtain a holdings look-through before implementation.")

with tab2:
    st.subheader("Corporate filing evidence")
    st.caption(f"{state['selection_rule']} Source snapshot downloaded {state['downloaded_on']}.")
    history = []
    for filing in facts["rows"]:
        year = filing["fiscal_year_end"]
        item = corporate_state(year, facts)
        history.append({
            "Fiscal year end": year,
            "Net income (USD M)": item["row"]["net_income"],
            "Operating cash flow (USD M)": item["row"]["operating_cash_flow"],
            "Owner earnings (USD M)": item["owner_earnings"],
            "Cash conversion": round(item["cash_conversion"], 3),
            "Cash state": item["cash_state"],
        })
    st.line_chart({"Net income": [row["Net income (USD M)"] for row in history], "Operating cash flow": [row["Operating cash flow (USD M)"] for row in history], "Owner earnings": [row["Owner earnings (USD M)"] for row in history]})
    st.dataframe(history, hide_index=True, width="stretch")
    row = state["row"]
    columns = st.columns(4)
    columns[0].metric("Cash conversion", "not known" if state["cash_conversion"] is None else f"{state['cash_conversion']:.3f}x")
    columns[1].metric("Owner earnings", money(state["owner_earnings"]))
    columns[2].metric("Current ratio", "not known" if state["current_ratio"] is None else f"{state['current_ratio']:.2f}x")
    columns[3].metric("Liabilities / equity", "not known" if state["liabilities_to_equity"] is None else f"{state['liabilities_to_equity']:.2f}x")
    st.markdown(
        f"**Tags for selected filing:** net income `{row['net_income_tag']}`; operating cash flow `{row['operating_cash_flow_tag']}`; capital spending `{row['capital_spending_tag']}`; equity `{row['equity_tag']}`."
    )
    st.warning("Cash-quality strength and leverage are intentionally separate: a Green cash state does not erase a Review leverage state.")

with tab3:
    st.subheader("Window stress, cost breakpoint, and failure tests")
    rows = []
    for label, estimate, result in (("All available", base_estimates, base_portfolio), ("Latest 36 months", stress_estimates, stress_portfolio)):
        rows.append({
            "Scenario": label,
            "Window": f"{estimate['first_month']} to {estimate['last_month']}",
            "Net-return estimate": "No feasible portfolio" if result is None else percent(result["net_return"]),
            "Volatility": "No feasible portfolio" if result is None else percent(result["volatility"]),
            "Weights": "No feasible portfolio" if result is None else ", ".join(f"{ticker} {weight:.0%}" for ticker, weight in result["weights"].items()),
        })
    st.dataframe(rows, hide_index=True, width="stretch")
    st.write("**AAPL candidate-range endpoints**")
    range_rows = []
    for requested_aapl in sorted({0.0, state["aapl_cap"]}):
        endpoint = search_constrained_mix(
            base_estimates,
            objective=OBJECTIVE,
            minimum_bil=MINIMUM_BIL,
            maximum_sleeve=MAXIMUM_SLEEVE,
            aapl_request=requested_aapl,
            aapl_cap=state["aapl_cap"],
            annual_cost=annual_cost,
            step=STEP,
        )
        range_rows.append({
            "Requested AAPL sleeve": percent(requested_aapl, 0),
            "Result": "No feasible portfolio" if endpoint is None else "Feasible",
            "Net-return estimate": "not known" if endpoint is None else percent(endpoint["net_return"]),
            "Volatility": "not known" if endpoint is None else percent(endpoint["volatility"]),
            "Weights": "not known" if endpoint is None else ", ".join(f"{ticker} {weight:.0%}" for ticker, weight in endpoint["weights"].items()),
        })
    st.dataframe(range_rows, hide_index=True, width="stretch")
    st.caption("This is a tested permission range, not a promise that the committee should implement the upper endpoint. The standalone AAPL cap does not include Apple already embedded in ACWI.")
    if shift[0] is None:
        st.warning("Window-shift comparison is not available because at least one scenario has no feasible portfolio.")
    else:
        st.metric("Largest base-to-window allocation shift", f"{shift[0]} {shift[1]:+.0%}")
        st.caption("A 25-point or greater shift requires committee review; it does not automatically trade the portfolio.")
    st.divider()
    st.write("**Net-of-cost feasibility breakpoint**")
    if breakpoint["last_feasible"] is None:
        st.error("No feasible portfolio exists even at 0 basis points under the selected inputs.")
    else:
        last_bps = breakpoint["last_feasible"]["cost_bps"]
        first = breakpoint["first_infeasible"]
        st.metric("Last feasible annual cost", f"{last_bps} bps")
        if first is None:
            st.success(f"The selected state remains feasible through {breakpoint['max_cost_bps']} bps on the disclosed {breakpoint['grid_step_bps']}-bp grid.")
        else:
            st.warning(
                f"First infeasible annual cost: {first['cost_bps']} bps on the same {breakpoint['grid_step_bps']}-bp grid. "
                "At that point the app defers rather than forcing a portfolio."
            )
    st.caption("This is a grid-based breakpoint, not an estimate between grid points. It uses the selected return window and asks for the full AAPL cap permitted by the selected filing state.")
    st.write("**State-by-cost sensitivity**")
    st.caption("These are design scenarios for the Green (10%), Amber (5%), and Red/Not known (0%) AAPL caps. They are not alternate claims about Apple’s actual filing state.")
    sensitivity_table = []
    for item in sensitivity_rows:
        result = item["portfolio"]
        sensitivity_table.append({
            "Design state": item["state"],
            "AAPL cap": percent(item["aapl_cap"], 0),
            "Annual cost": f"{item['cost_bps']} bps",
            "Portfolio feasibility": "Feasible" if result is not None else "No feasible portfolio",
            "Net-return estimate": "not known" if result is None else percent(result["net_return"]),
            "Volatility": "not known" if result is None else percent(result["volatility"]),
        })
    st.dataframe(sensitivity_table, hide_index=True, width="stretch")
    max_feasible_by_state = {}
    for item in sensitivity_rows:
        if item["portfolio"] is not None:
            max_feasible_by_state[item["state"]] = item["cost_bps"]
    st.bar_chart({"Maximum feasible cost (bps)": max_feasible_by_state})
    st.caption("The Red/Not known row reports portfolio feasibility only. The corporate gate still requires DEFER and permits no AAPL sleeve in that state.")
    probe_state = missing_input_probe(fiscal_year, facts)
    st.write("**Required fail-safe test**")
    st.code(f"Missing operating cash flow -> state {probe_state['cash_state']} -> AAPL cap {probe_state['aapl_cap']:.0%} -> action {probe_state['action']}")
    st.write("**Reasonableness check**")
    st.caption("The corporate calculation is independently recomputable from the displayed EDGAR values. The portfolio check reruns the same source data under all-history and latest-36-month windows; no estimate is presented as a forecast.")

with tab4:
    st.subheader("Manual generative-AI memo guard")
    st.caption("Manual fallback is intentional: an approved generative-AI system can draft the explanation, while this app controls the numeric evidence packet and audits the result.")
    packet = evidence_packet(state, portfolio)
    prompt = build_prompt(packet)
    st.text_area("Copy this bounded prompt into the approved AI system", prompt, height=300)
    memo = st.text_area("Paste the AI response here for audit", height=180, placeholder="Paste an AI-generated committee explanation here.")
    if memo.strip():
        unsupported = audit_numbers(memo, packet)
        if unsupported:
            st.error("Unsupported numeric claims: " + ", ".join(unsupported))
        else:
            st.success("Every numeric token in the pasted memo appears in the printed evidence packet.")
        st.markdown(memo)
    st.caption("A final submission must retain the exact prompt, full response, audit outcome, a challenged output, and the student's disposition in the validation record.")

with tab5:
    st.subheader("Data card and reproducible lineage")
    st.markdown(
        """| Input | Source / as-of | Definition and transformation | Exclusions / handling |
|---|---|---|---|
| Apple annual filings | [SEC EDGAR company facts](https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json), snapshot downloaded 2026-12-09 | 10-K annual facts only; latest filing wins; USD millions. Owner earnings = OCF - capex; cash conversion = OCF / net income. | Missing required filing fact becomes `Not known`; no estimate is made. |
| BIL, IEF, LQD, ACWI | Retained Project 2 `prices.csv`; October 2021–September 2026 | Monthly adjusted-close prices; return = month-over-month change; annual return estimate = arithmetic monthly mean x 12; volatility = sample monthly standard deviation x sqrt(12). | Any blank, nonnumeric, nonpositive, or misaligned observation causes a visible input error. |
| AAPL | Yahoo Finance chart endpoint, adjusted-close monthly series, downloaded 2026-12-09; October 2021–September 2026 | Same return and volatility method as core sleeves; retained in `data/prices.csv`. | Null adjusted-close observations are excluded before retention; retained file has 60 aligned positive monthly prices. |
| Design constraints | Committee mandate in this app | 3–5 year horizon; 6.5% historical net-return target; at least 10% BIL; no sleeve above 70%; 5-point allocation steps. | Constraints are design choices, clearly separated from filing facts and historical estimates. |"""
    )
    st.caption("The previous Project 1 $131.61 valuation and $337 September 17, 2026 price are not used here because they are a different dated valuation context. This app does not mix them into the 2026 filing and price-series decision.")
    st.caption("The AAPL cap is a standalone sleeve limit. It does not calculate Apple’s embedded weight inside ACWI, so it is not a total issuer-exposure limit.")
    visible = output_markdown(state, estimates, portfolio, stress_estimates, stress_portfolio, breakpoint, verdict, reason)
    st.download_button("Download visible executed output (.md)", visible, file_name="visible_output.md", mime="text/markdown")
