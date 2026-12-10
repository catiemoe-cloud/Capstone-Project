# Video 2 Recording Script — Technical Walkthrough and Validation

**Target duration:** 5–6 minutes (maximum 10:00)  
**Use after recording:** Replace this draft with a corrected verbatim transcript in `transcripts/transcript-video-2.txt`.

## 0:00–0:20 — Opening disclosure

**Show:** Your face on camera, then `README.md`.

**Say:**

> I used Codex, GPT-5.6-Terra medium, for coding, research organization, debugging, and documentation drafting. The analysis and decision are mine. This is educational work, not investment advice.

## 0:20–1:10 — Repository and reproducibility

**Show:** GitHub repository root, README “Run the app from GitHub,” then `requirements.txt`.

**Say:**

> This repository is designed to run on another computer. The README starts with cloning the repository, creating a virtual environment, installing the pinned Streamlit requirement, and running `python -m streamlit run app.py`. No API key, paid data service, or local file path is needed for the default app because the retained SEC and price data are included in the repository.
>
> A separate external reviewer successfully ran the app on Windows from the README instructions. The full dashboard loaded, and changing Annual Portfolio Cost recalculated the portfolio without an error.

## 1:10–2:15 — Corporate data flow

**Show:** `data/aapl_10k_facts.json`, then `corporate.py` functions `load_facts()` and `corporate_state()`.

**Say:**

> The corporate component uses retained Apple annual 10-K facts from SEC EDGAR. The values are in millions of dollars, and the source tags are stored with the values. For the selected fiscal year, code calculates owner earnings as operating cash flow minus capital spending, and cash conversion as operating cash flow divided by net income.
>
> For FY2026, owner earnings are $136,056 million and cash conversion is 1.098x. Those results create a Green cash-quality state and permit an AAPL cap of 10%. A missing required cash-flow fact does not get estimated: the state becomes Not known, the cap becomes 0%, and the action becomes Defer.

## 2:15–3:15 — Portfolio data flow and constraints

**Show:** `portfolio_capstone.py`, especially `estimate_from_prices()`, `evaluate_portfolio()`, and `search_constrained_mix()`.

**Say:**

> The investment component uses retained monthly adjusted-close prices for BIL, IEF, LQD, ACWI, and AAPL. It calculates monthly returns, annualizes the arithmetic mean return, and annualizes sample volatility. The constrained search checks that weights sum to 100%, remain long-only, meet the 6.5% historical net-return target, keep at least 10% in BIL, keep every sleeve at or below 70%, and keep AAPL at or below the filing-based cap.
>
> The default FY2026 result uses 70% BIL, 20% ACWI, and 10% AAPL. Its historical net-return estimate is 6.80%, and annualized volatility is 4.98%.

## 3:15–4:30 — Cross-component safeguard and direct tests

**Show:** `test_capstone.py`, then the app’s Stress and validation tab.

**Say:**

> The most important integration test checks a contradiction rather than just a positive result. Apple’s cash-quality state is Green, but liabilities to equity are 2.61x, which is a Review state. The code allows the 10% cap but keeps the investment action at Committee Review. That prevents a cash-flow pass from silently becoming unconditional approval.
>
> The repository has nine direct tests. They cover the FY2026 calculation, FY2025 state change, missing-data fail-safe, cap enforcement, the cash-quality/leverage contradiction, feasible allocation endpoints, high-cost infeasibility, cost breakpoint, and state-by-cost sensitivity. All nine pass.

## 4:30–5:50 — AI-off changed-input test

**Show:** `docs/validation-and-ai-use.md`, Locked Changed-Input Record. Then show the running app at 375 bps in the Portfolio decision tab.

**Say:**

> My highest-risk changed-input test was annual portfolio cost because the portfolio only narrowly clears its 6.5% target at zero cost. With AI off, I wrote and pushed a prediction commit before running the test. I held FY2026, the Green 10% AAPL cap, and all 59 return observations fixed. I changed only annual cost from 0 to 375 basis points.
>
> The prediction matched the result. Net return moved from 6.80% to 6.84%, BIL fell from 70% to 20%, ACWI rose from 20% to 70%, and AAPL stayed at 10%. Volatility increased from 4.98% to 12.11%. The portfolio remained feasible, so the action stayed Committee Review and the system verdict stayed Approve for Monitored Pilot.

## 5:50–6:15 — Limitation and close

**Show:** README limitation about ACWI look-through or decision memo.

**Say:**

> One important limitation is that the 10% AAPL cap applies to the standalone AAPL sleeve. ACWI may also contain Apple, and the app does not estimate that embedded exposure. The committee needs holdings look-through before implementation. The app is reproducible and validated, but it does not claim to establish total Apple issuer exposure or forecast returns.
