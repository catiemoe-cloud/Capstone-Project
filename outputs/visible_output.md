# Apple Cash-to-Conviction Gate — Visible Executed Output

Built with **Codex (GPT-5.6-Terra medium)** for coding, research organization, and debugging; the analysis and decision are mine. Education, not investment advice.

## Run boundary

- Executed: December 9, 2026.
- Filing selection: fiscal year ended 2026-09-26.
- Return window: 59 monthly returns, 2021-10 through 2026-09.
- Annual portfolio cost: 0 basis points.
- AAPL request: the full state-derived cap.

## Corporate gate

- SEC source: <https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json>; snapshot downloaded 2026-12-09.
- Rule: 10-K annual facts only; latest filing wins for a duplicated fiscal period; USD millions.
- Net income: $132,175M [`NetIncomeLoss`].
- Operating cash flow: $145,097M [`NetCashProvidedByUsedInOperatingActivities`].
- Capital spending: $9,041M [`PaymentsToAcquirePropertyPlantAndEquipment`].
- Owner earnings: $136,056M (operating cash flow - capital spending).
- Cash conversion: 1.098x (operating cash flow / net income).
- Cash-quality state: Green.
- Liabilities/equity: 2.61x; leverage state: Review.
- AAPL maximum candidate allocation: 10%.

## Base portfolio

- Historical net-return estimate: 6.80%.
- Annualized volatility: 4.98%.
- Weights: BIL 70%, IEF 0%, LQD 0%, ACWI 20%, AAPL 10%.
- Checks: weights sum to 100% PASS; long-only PASS; historical net-return estimate at least 6.5% PASS; BIL at least 10% PASS; no sleeve above 70% PASS; AAPL at or below the 10% cash-quality cap PASS.

## AAPL permission-range endpoints

- 0% standalone AAPL: 60% BIL / 40% ACWI; 6.69% historical net-return estimate; 6.03% annualized volatility; all displayed constraints pass.
- 10% standalone AAPL: 70% BIL / 20% ACWI / 10% AAPL; 6.80% historical net-return estimate; 4.98% annualized volatility; all displayed constraints pass.
- The 0%–10% range is a standalone AAPL-sleeve permission range, not a total Apple issuer-exposure range. ACWI can also hold Apple; holdings look-through is required before implementation.

## Window stress

- Latest-36-month window: 2023-09 through 2026-09.
- Weights: BIL 70%, IEF 15%, LQD 0%, ACWI 5%, AAPL 10%.
- Largest base-to-window allocation shift: IEF +15 percentage points. This does not reach the 25-point review threshold.

## Net-of-cost feasibility breakpoint

- Cost grid: 0–500 basis points in 25-basis-point increments; requested AAPL sleeve remains the FY2026 Green 10% cap.
- Last feasible annual cost: **400 basis points**.
- First infeasible annual cost: **425 basis points**.
- This is a discrete grid result, not an interpolated threshold. At 425 basis points, the app returns no feasible portfolio and defers rather than forcing a mandate-breaking allocation.

## State-by-cost sensitivity

These are design scenarios for the AAPL cap, not alternative claims about Apple’s actual FY2026 filing state.

| Design state | AAPL cap | Net-return estimate at 0 bps | Last feasible cost on 25-bp grid | First infeasible cost |
|---|---:|---:|---:|---:|
| Green | 10% | 6.80% | 400 bps | 425 bps |
| Amber | 5% | 6.75% | 325 bps | 350 bps |
| Red / Not known | 0% | 6.69% | 225 bps | 250 bps |

The Red / Not known row reports portfolio feasibility only; the corporate gate still sets AAPL to 0% and requires `DEFER`.

## Committee result

- Investment action: **COMMITTEE REVIEW**.
- System verdict: **APPROVE FOR MONITORED PILOT**.
- Reason: the leverage screen requires review. A Green cash-quality state does not override the 2.61x liabilities/equity review flag.

## Failure handling observed in tests

- Removing operating cash flow in memory only produces `Not known`, a 0% AAPL cap, and `DEFER`; the retained SEC file is not changed.
- On the disclosed cost grid, 425 basis points is the first infeasible result; 500 basis points also has no feasible portfolio. The app displays both outcomes rather than raising an error.
