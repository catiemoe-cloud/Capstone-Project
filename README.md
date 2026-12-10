# Apple Cash-to-Conviction Gate

Built with **Codex (GPT-5.6-Terra medium)** for coding, research organization, debugging, and documentation drafting; the analysis and committee decision are mine. Education, not investment advice.

## Decision and intended committee

This locally runnable application supports the buy-side investment committee used in Project 1. Its educational mandate is a **3–5 year cautious-growth horizon**, with quarterly monitoring. It asks whether AAPL may be considered as a capped satellite sleeve in a diversified BIL/IEF/LQD/ACWI core.

The app makes two separate decisions:

1. **Investment action:** pilot candidate, committee review, or defer AAPL.
2. **System verdict:** approve for monitored pilot or defer when data, constraints, or state checks do not support use.

Apple’s filing-based cash-quality state is a material input: it controls the maximum AAPL allocation the portfolio search may request.

```text
Apple 10-K cash-quality state -> AAPL maximum candidate weight -> constrained portfolio result
```

## What I reused and repaired

This Capstone builds on prior course work instead of presenting an unrelated third system.

| Prior component | Reused foundation | Capstone repair or improvement |
|---|---|---|
| Project 1 — Apple corporate-finance analysis | Apple filing-based operating and cash-flow analysis, plus the practice of validating reported values against the 10-K. | Replaced the stale Project 1 valuation/price comparison with retained FY2022–FY2026 SEC annual facts. The app calculates cash conversion and owner earnings, keeps missing facts as `Not known`, and separates leverage review from cash quality. |
| Project 2 — cautious-growth portfolio | Retained monthly-price data, historical return/volatility calculations, transparent five-point constrained search, mandate checks, and stress-testing approach. | Added AAPL as a guarded satellite sleeve whose maximum weight comes from the filing state. Added a no-feasible-portfolio result, a net-of-cost breakpoint, state-by-cost sensitivity, and a visible standalone-versus-ACWI look-through limitation. |

The result is intentionally not an AI-generated portfolio. Code applies the committee’s disclosed constraints; the bounded AI component explains the printed cash-quality and leverage tension, then its numeric claims are audited before use.

## Current default result

Using fiscal year ended September 26, 2026, all 59 monthly returns from October 2021 through September 2026, and zero stated annual cost:

- Cash-quality state: **Green**; cash conversion **1.098x**; owner earnings **$136,056M**.
- Leverage state: **Review**; liabilities/equity **2.61x**.
- AAPL maximum candidate allocation: **10%**.
- Constrained portfolio: **70% BIL / 20% ACWI / 10% AAPL**; **6.80%** historical net-return estimate and **4.98%** annualized volatility.
- System verdict: **Approve for monitored pilot**; investment action: **Committee review** because the leverage screen requires review.
- Net-of-cost breakpoint: the Green-state search remains feasible through **400 bps** and first becomes infeasible at **425 bps**, measured on the disclosed 25-bp grid.

These are historical calculations, not predictions or a personal recommendation. See [visible executed output](outputs/visible_output.md).

The AAPL cap is a standalone sleeve cap. ACWI can already hold Apple, and this app does not estimate ACWI’s current Apple constituent weight. The 10% value is therefore not a total issuer-exposure limit; it is an intentional active Apple tilt that requires holdings look-through before implementation.

## Mandate and design choices

The 6.5% historical net-return target is an educational design parameter inherited from Project 2’s 2.5% inflation-planning assumption plus a 4.0-point real-return objective; it is not a claim about a particular client. The 10% BIL minimum is a liquidity reserve, the 70% sleeve maximum limits concentration, and the 5-point allocation grid keeps the constrained search inspectable. Every one is a design choice, not a filing fact.

| State | Filing-based rule | AAPL cap |
|---|---|---:|
| Green | Cash conversion at least 1.00x and latest owner earnings at least the median of the most recent three fiscal years | 10% |
| Amber | A known cash-quality rule fails without a Red trigger | 5% |
| Red | Cash conversion below 0.95x or two consecutive owner-earnings-below-median results | 0% |
| Not known | A required filing fact is missing | 0% |

The 10% and 5% caps are design constraints. They do not come from Apple’s filing.

## Run the app from GitHub

The default app is fully local and portable: it uses only the retained files in this repository. It does **not** need an API key, login, database, or local file path from my computer.

**Requirements:** Git and Python 3.10 or newer. Install Python from [python.org](https://www.python.org/downloads/) if `python3 --version` (macOS/Linux) or `py --version` (Windows) is unavailable.

### macOS or Linux

Open Terminal and paste these commands one at a time:

```bash
git clone https://github.com/catiemoe-cloud/Capstone-Project.git
cd Capstone-Project
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Streamlit will print a local address, normally `http://localhost:8501`. Open that address in a browser if it does not open automatically. Leave the Terminal running while using the app; press `Ctrl+C` in that Terminal to stop it.

### Windows PowerShell

Open **PowerShell** and paste these commands one at a time:

```powershell
git clone https://github.com/catiemoe-cloud/Capstone-Project.git
cd Capstone-Project
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install --upgrade pip
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

If PowerShell blocks activation, run this once in that PowerShell window, then repeat the activation line:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
```

### Confirm the clone before opening the app

From the cloned `Capstone-Project` folder, run:

```bash
python3 test_capstone.py
```

On Windows, use `py test_capstone.py` instead. The expected result is **nine PASS lines**. This test does not require internet access after the repository has been cloned.

## Troubleshooting

- **`git: command not found`** — install Git from [git-scm.com](https://git-scm.com/downloads), then reopen Terminal or PowerShell.
- **`No module named streamlit`** — activate `.venv` again, then run `python -m pip install -r requirements.txt` (or `py -m pip install -r requirements.txt` on Windows).
- **`Address already in use`** — run `python -m streamlit run app.py --server.port 8502`, then open `http://localhost:8502`.
- **A data-file error** — confirm that the command is being run inside the cloned `Capstone-Project` folder and that `data/` was not moved or renamed.

## Test

```bash
python3 test_capstone.py
```

Expected result: **nine PASS lines**. Tests cover FY2026 calculations, FY2025 state change, missing-filing fail-safe, AAPL-cap enforcement, the Green-cash/Review-leverage contradiction, no-feasible-portfolio handling, the 400-bp/425-bp Green-state feasibility breakpoint, and state-by-cost cap enforcement.

The **Stress and validation** tab adds two decision-relevant additions beyond the base portfolio calculation:

- A cost breakpoint test finds the last feasible and first infeasible annual cost on a 25-basis-point grid.
- A state-by-cost sensitivity table and chart show how the Green (10%), Amber (5%), and Red/Not known (0%) design caps interact with costs. These are sensitivity scenarios, not claims that Apple has every state.

For a future Locked Changed-Input Record, write your own prediction with AI closed, commit it, then use the **10-K fiscal year end** control to change FY2026 to FY2025. The state changes from Green/10% cap to Amber/5% cap. Do not use this already-known result as a final prediction; select a new student-authored test condition before submission.

## Data card and lineage

| Input | Source and as-of | Transformation | Exclusions / failure behavior |
|---|---|---|---|
| Apple annual facts | [SEC EDGAR company facts](https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json) and [Apple FY2026 10-K](https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm), retained snapshot downloaded 2026-12-09 | 10-K annual facts only; latest filing wins; USD millions. Owner earnings = operating cash flow - capex; cash conversion = operating cash flow / net income. | Missing required fact returns `Not known`; it is never estimated. |
| BIL, IEF, LQD, ACWI | Retained Project 2 monthly adjusted-close input, October 2021–September 2026; individual source pages and original download date are in `data/core_price_provenance.md` | Month-over-month returns; arithmetic monthly mean x 12; sample monthly standard deviation x square root of 12. | Blank, nonnumeric, nonpositive, or misaligned inputs raise a visible input error. |
| AAPL | [Yahoo Finance chart endpoint](https://query1.finance.yahoo.com/v8/finance/chart/AAPL?period1=1633046400&amp;period2=1790812800&amp;interval=1mo&amp;events=history&amp;includeAdjustedClose=true), monthly adjusted-close series, downloaded 2026-12-09; October 2021–September 2026 | Same historical return and volatility method as the core sleeves. | Null adjusted-close observations were excluded before retention; `data/prices.csv` contains 60 aligned positive months. |

The Project 1 $131.61 per-share value and recorded $337 price are not used in this app because they are dated September 17, 2026 valuation context, not current price evidence for this decision.

## Generative-AI component

The **AI memo guard** tab creates a fixed evidence packet and exact prompt for an approved generative-AI system. Paste the response back into the app; the app flags every number not printed in the evidence packet. AI may explain the cash-quality/leverage tension, but cannot calculate the state, alter an AAPL cap, bypass constraints, or introduce unprinted numeric evidence.

The final record must retain the exact prompt, response, audit result, an intentionally challenged/incorrect AI output, and my decision to reject, correct, or qualify it. See [validation-and-ai-use.md](docs/validation-and-ai-use.md).

## Project map

- `corporate.py` — filing metrics, state rules, leverage review, and missing-input probe.
- `portfolio_capstone.py` — Project 2-style historical estimates and constrained search with AAPL cap.
- `app.py` — Streamlit dashboard, stress handling, data card, AI prompt, and number guard.
- `data/aapl_10k_facts.json` — retained SEC snapshot with XBRL tags.
- `data/prices.csv` — retained aligned monthly adjusted-close data.
- `test_capstone.py` — direct validation tests.
- `docs/` — decision memo, evidence graph, AI-use record, launch post, audit, and manifest.
