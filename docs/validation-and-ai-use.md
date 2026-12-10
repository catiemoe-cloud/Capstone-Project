# Validation and AI-Use Record

Built with **Codex (GPT-5.6-Terra medium)** for coding, research organization, debugging, and documentation drafting; the analysis and decision are mine. Education, not investment advice.

## Data cards and reproducible lineage

| Input | Source / as-of | Definition and transformation | Exclusions and failure behavior |
|---|---|---|---|
| Apple annual facts | [SEC EDGAR Apple company facts](https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json) and [FY2026 10-K](https://www.sec.gov/Archives/edgar/data/320193/000032019326000026/aapl-20260926.htm), retained in `data/aapl_10k_facts.json`, downloaded 2026-12-09 | 10-K annual facts only; latest filing wins for duplicate fiscal periods; USD millions. Owner earnings = operating cash flow - capital spending; cash conversion = operating cash flow / net income. | Missing required fact is `Not known`; it is never estimated. |
| Core portfolio prices | Existing Project 2 `prices.csv`, retained as the BIL/IEF/LQD/ACWI columns in `data/prices.csv`; October 2021–September 2026. Yahoo pages and original download date are in `data/core_price_provenance.md`. | Monthly adjusted-close values. Return = month-over-month percent change; annual return estimate = arithmetic monthly mean x 12; volatility = sample monthly standard deviation x square root of 12. | Blank, nonnumeric, nonpositive, or misaligned values create a visible input error. |
| AAPL prices | Yahoo Finance chart endpoint: <https://query1.finance.yahoo.com/v8/finance/chart/AAPL?period1=1633046400&interval=1mo&events=history&includeAdjustedClose=true>; downloaded 2026-12-09; exact retained period ends 2026-09 | Adjusted-close month-end values, October 2021–September 2026, placed in the same aligned monthly file and transformed by the same method as the core sleeves. | Null adjusted-close values were excluded before retention. The retained series has 60 positive aligned monthly prices. |
| Portfolio rules | This app’s documented educational mandate | 3–5 year horizon; 6.5% historical net-return target; 10% BIL floor; 70% sleeve cap; five-point allocation grid. | Design rules—not filing facts, forecasts, or client-specific suitability claims. |

## Executed results and reasonableness checks

Default run: FY2026 filing selection, all 59 monthly returns, 0 basis-point cost.

| Check | Result | Evidence |
|---|---|---|
| SEC corporate calculation | FY2026 owner earnings = $136,056M and cash conversion = 1.098x. | `test_capstone.py`; `outputs/visible_output.md` |
| Independent corporate-output comparison | The retained snapshot agrees with the existing separate EDGAR annual-facts script output: FY2026 net income $132,175M, operating cash flow $145,097M, capex $9,041M, and owner earnings $136,056M. | Existing `../project-2/edgar-buffett/scripts/edgar_financials.py` output run 2026-12-09; retained snapshot |
| State handoff | FY2026 = Green -> 10% AAPL cap; FY2025 = Amber -> 5% AAPL cap. | `test_capstone.py` |
| Cross-component contradiction | FY2026 Green cash quality permits the 10% cap, while 2.61x liabilities/equity is `Review`; the integrated action remains `COMMITTEE REVIEW`, not an unconditional allocation. | `test_green_cash_quality_does_not_override_leverage_review` |
| Missing-input fail-safe | Removing operating cash flow in memory only gives Not known -> 0% AAPL cap -> DEFER. | `test_capstone.py`; app Validation tab |
| Cap enforcement | Default result has AAPL at 10%, not above its Green cap. | `test_capstone.py`; visible output |
| Default mandate result | 70% BIL / 20% ACWI / 10% AAPL; 6.80% historical net-return estimate; 4.98% volatility; all displayed checks pass. | visible output |
| AAPL permission-range endpoints | At the Green state, both 0% and 10% standalone AAPL requests have feasible portfolios that pass the displayed constraints. | `test_capstone.py`; app Stress and validation tab |
| Window reasonableness | Latest 36 months changes to 70% BIL / 15% IEF / 5% ACWI / 10% AAPL. Largest change: IEF +15 points. | visible output |
| No-feasible handling | At a 500-basis-point annual cost, the search returns no feasible portfolio and the app displays it instead of dereferencing `None`. | `test_capstone.py`; app Portfolio tab |
| Cost breakpoint | With FY2026 Green state, all-history returns, full 10% AAPL cap, and a disclosed 25-bp cost grid, 400 bps is the last feasible point and 425 bps is the first infeasible point. | `test_cost_breakpoint_is_reproducible_on_the_disclosed_grid`; Stress and validation tab |
| State-by-cost sensitivity | Green/10%, Amber/5%, and Red/Not known/0% design caps are recomputed at 0, 100, 200, 300, 400, 425, and 500 bps. Every feasible row keeps AAPL at or below its stated cap. | `test_state_cost_sensitivity_respects_each_disclosed_cap`; Stress and validation tab |
| App execution | Streamlit `AppTest` opened all five tabs without exceptions; FY2025, 500-bp cost, and missing-input probe were exercised. | December 9, 2026 local verification |
| Clean-clone portability | A fresh clone of the public repository passed all nine direct tests and launched Streamlit with the README’s `python -m streamlit run app.py` command. | December 10, 2026 developer verification; `docs/cold-run.md`. This is not a substitute for the required independent reviewer cold run. |
| External cold run | Allie Vinatieri ran the app on Windows from the README instructions. The full five-tab dashboard loaded; increasing Annual Portfolio Cost recalculated the displayed portfolio values; no error occurred. | Thursday, December 10, 2026, approximately 12:30 PM; about two minutes to locate directions and complete the run; `docs/cold-run.md`. Starting commit and literal terminal transcript were not retained and are not reconstructed. |
| Numeric guard behavior | A packet-supported memo produced no unsupported numeric tokens; a deliberate challenge string containing 12% and 15% was flagged. | Direct `ai_guard.audit_numbers` check, December 9, 2026. This is a guard test, not the required final saved AI response. |

## Material AI-use record

| Interaction date | Tool / model | Key prompt or task | What it produced | How I verified it / limitation |
|---|---|---|---|---|
| 2026-12-09 | Codex, GPT-5.6-Terra medium | “Use Apple’s 10-K filings and existing Project 1/2 components to identify a real shared signal and design an integrated system.” | The cash-quality handoff concept, documentation structure, and implementation assistance. | I verified all filing values by rerunning the existing SEC annual-facts script and retaining the exact inputs/tags. The model could organize code and documentation but could not decide my committee action or establish a client mandate. |
| 2026-12-09 | Codex, GPT-5.6-Terra medium | “Audit the proposed app against Project 1 and Project 2 feedback; make missing data, high cost, and decision text fail safely.” | Code changes, tests, and feedback-prevention checklist. | I ran nine direct tests and an interactive Streamlit test. The initial missing-input probe exposed a formatting defect in the AI packet; I fixed it and reran the probe with no exception. |
| 2026-12-09 | Codex, GPT-5.6-Terra medium | “Add a reproducible cost breakpoint and a state-by-cost sensitivity view without changing the sources or decision rules.” | Grid-based cost-breakpoint and cap-sensitivity helpers, dashboard table/chart, and two direct tests. | I reran the nine-test suite and checked the app opens without exceptions. The 400/425-bp Green breakpoint is a reproducible grid output, not a forecast. |

## Generative-AI memo guard — completed manual protocol

`ai_guard.py` is the load-bearing manual fallback component. It creates a bounded prompt using only code-printed facts, state, cap, and portfolio result, then audits all numeric tokens in a pasted AI response. The AI task is explanation of the cash-quality/leverage tension; code owns all calculations and constraints. The component is identified in the submission manifest as `ai_guard.py`, functions `build_prompt()` and `audit_numbers()`.

**Run boundary:** December 10, 2026; FY2026 Green state; all 59 monthly returns; zero annual cost. The prompt below was generated by `build_prompt()` from the same code packet displayed in the app. Codex (GPT-5.6-Terra medium) produced the response below. The output is a bounded committee explanation, not a calculation, forecast, or decision engine.

### Exact prompt

```text
Write a 90- to 130-word committee explanation using ONLY the evidence packet below. Do not add a number, price, forecast, or recommendation label that is not printed. Explain the cash-quality and leverage tension, then use exactly the permitted action label.

EVIDENCE PACKET
Fiscal year end: 2026-09-26
Net income: $132,175M [NetIncomeLoss]
Operating cash flow: $145,097M [NetCashProvidedByUsedInOperatingActivities]
Capital spending: $9,041M [PaymentsToAcquirePropertyPlantAndEquipment]
Owner earnings: $136,056M [computed OCF - capex]
Cash conversion: 1.098x [computed OCF / net income]
Three-year owner-earnings median: $108,807M
Current ratio: 1.02x
Liabilities/equity: 2.61x
Cash-quality state: Green
Leverage state: Review
AAPL maximum: 10%
Permitted action label: COMMITTEE REVIEW
Portfolio historical net-return estimate: 6.80%
Portfolio annualized volatility: 4.98%
Portfolio weights: BIL 70%, IEF 0%, LQD 0%, ACWI 20%, AAPL 10%
```

### Pasted AI response — accepted after guard check

> Apple reported $145,097M of operating cash flow against $132,175M of net income, producing cash conversion of 1.098x. Owner earnings were $136,056M, above the printed $108,807M median. Those results create a Green cash-quality state and permit an AAPL maximum of 10% under the app’s stated rule. However, liabilities/equity is 2.61x and the leverage state is Review. The constrained portfolio has a 6.80% historical net-return estimate, 4.98% annualized volatility, 70% BIL, 20% ACWI, and 10% AAPL. The permitted action label is COMMITTEE REVIEW because cash-quality strength does not remove the balance-sheet concern. This is an explanation of printed historical evidence, not a price forecast or personal investment advice.

`audit_numbers()` returned `[]`: every numeric token was in the generated evidence packet. I **accepted** this explanation only as a plain-language summary of code-printed facts. I did not accept it as authority to alter the cap, the constraints, or the action.

### Challenged AI response — rejected

> Apple should receive 15% because its operating cash flow is $150,000M and the leverage risk is immaterial.

`audit_numbers()` returned `['15%', '$150,000M']`. I **rejected** this output: both numbers are unsupported by the packet, 15% exceeds the printed 10% AAPL maximum, and calling leverage immaterial contradicts the printed `Review` state. The corrected disposition is the accepted bounded response above, with `COMMITTEE REVIEW` retained.

## Locked Changed-Input Record — student-only, AI closed

> The prediction below was written by me with AI closed. It is committed and pushed before I run the changed input. The actual-result section remains blank until the AI-off test is complete.

### AI-off prediction

- AI-off timestamp: December 10, 2026, 12:55 PM EST
- Starting repository commit: `cc4eadf80d61850b162691a236bdf3195f7b0e2b`
- App settings held fixed: I would keep the fiscal year at FY2026-09-26, use all 59 monthly return observations, and keep Apple in the Green state with a 10% AAPL cap. The only input I would change is annual portfolio cost.
- Exact input changed and units: I would change the annual portfolio cost, measured in basis points per year.
- Old value: The current cost is 0 bps.
- New value: I would test 375 bps, which equals 3.75% per year.
- Expected numeric effect: I predict the net-return estimate would move from about 6.80% to approximately 6.84%. This prediction is based on the app’s formula: net return = gross historical return − annual cost. At 375 bps, the optimizer would need to select a higher-gross-return mix. If its gross return is about 10.59%, then 10.59% - 3.75% = 6.84%. So the net return would rise by about 0.04 percentage points, but only because the portfolio would take on more market exposure to offset the higher cost.
- Expected allocation effect: I predict BIL would decrease from 70% to about 20%, while ACWI would increase from 20% to about 70%. AAPL would likely stay at 10% because its Green-state cap is fixed. This makes sense because ACWI has a higher historical return than BIL, so the optimizer would need more ACWI to keep the net return above the 6.5% requirement after subtracting the 3.75% cost.
- Feasibility: I predict the portfolio would still be feasible because the estimated net return of about 6.84% would still be above the app’s 6.5% target.
- Expected decision effect: I predict the action and verdict would stay committee review/approve for monitored pilot. The cost would be much higher, but the portfolio would still meet the return target. Apple’s leverage review flag also would not change because the fiscal-year filing inputs are being held fixed.
- Why annual cost is a high-risk assumption: Annual cost is high risk because the original portfolio only clears the 6.5% target by around 0.30 percentage points. A higher cost directly lowers net return through the formula above, so the optimizer has to make major allocation changes to compensate. In this example, it would shift heavily from BIL into ACWI, increasing market risk. Since the app’s documented breakpoint is 425 bps, I would expect a small additional increase beyond 375 bps to potentially make the portfolio infeasible and change the system verdict to DEFER.

### Actual AI-off result — do not complete until after the run

- Run timestamp: December 10, 2026, 1:13 PM EST
- Before-output location: Portfolio decision tab, Selected constrained portfolio section, with annual cost at 0 bps.
- Baseline at 0 bps: net-return estimate 6.80%; volatility 4.98%; BIL 70%, IEF 0%, LQD 0%, ACWI 20%, AAPL 10%; investment action `COMMITTEE REVIEW`; system verdict `APPROVE FOR MONITORED PILOT`.
- After-output location: Portfolio decision tab, Selected constrained portfolio section, with annual cost at 375 bps.
- Actual result at 375 bps (3.75% annually): net-return estimate 6.84%; volatility 12.11%; BIL 20%, IEF 0%, LQD 0%, ACWI 70%, AAPL 10%.
- Feasibility and constraints: feasible; the portfolio still passed the 6.5% net-return target and all allocation constraints.
- Actual action and system-verdict effect: investment action remained `COMMITTEE REVIEW`; system verdict remained `APPROVE FOR MONITORED PILOT`.
- Did the result match my prediction?: Yes. I predicted that the portfolio would remain feasible, keep the same action and verdict, reduce BIL from 70% to about 20%, increase ACWI from 20% to about 70%, and keep AAPL at 10%. Those predictions matched the actual result.
- Why net return increased despite the higher cost: The app uses the formula net return = gross return − annual cost. To absorb the 3.75% annual cost and still clear the 6.5% target, the optimizer moved much more of the portfolio into ACWI, which has a higher historical return but also much higher volatility. That is why net return increased slightly from 6.80% to 6.84%, while volatility jumped from 4.98% to 12.11%.
