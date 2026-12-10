# Apple Cash-to-Conviction Gate

> Historical concept note. The runnable implementation and current results are in `README.md`, `outputs/visible_output.md`, and `docs/validation-and-ai-use.md`; those files control if this early concept note differs.

## One-sentence idea

Build a filing-based system that decides whether Apple may receive an **Apple satellite allocation** inside a cautious portfolio by passing Apple’s 10-K cash-quality result into the investment allocation rules.

The system produces two committee decisions:

1. **Investment action:** allow, reduce, or block the Apple satellite allocation.
2. **System decision:** approve, revise, defer, or reject the system for committee use.

## Why this is a strong Capstone integration

This is not a new third project. It combines:

- **Corporate component:** the Project 1-style Apple financial analysis using 10-K operating cash flow, net income, capital spending, liquidity, and leverage facts.
- **Investment component:** the Project 2 cautious-growth allocation engine and its constraints, stress tests, monitor, committee action, and visible-output pattern.

The material handoff is one explicit code value:

```text
Apple 10-K cash-quality state → maximum allowed AAPL satellite weight
```

The portfolio cannot allocate to Apple until the corporate component produces a valid, guarded state. That gives the two components a real dependency rather than two dashboards placed beside each other.

## Real filing evidence — Apple 10-K facts

Source: SEC EDGAR company facts for Apple Inc., CIK `0000320193`; five annual 10-K fiscal years. All dollars below are USD billions, rounded from the EDGAR facts output.

| Fiscal year end | Net income | Operating cash flow | Owner earnings* | Cash conversion** | Current ratio | Liabilities / equity |
|---|---:|---:|---:|---:|---:|---:|
| 2022-09-24 | 99.8 | 122.2 | 111.4 | 1.224x | 0.88x | 5.96x |
| 2023-09-30 | 97.0 | 110.5 | 99.6 | 1.140x | 0.99x | 4.67x |
| 2024-09-28 | 93.7 | 118.3 | 108.8 | 1.262x | 0.87x | 5.41x |
| 2025-09-27 | 112.0 | 111.5 | 98.8 | 0.995x | 0.89x | 3.87x |
| 2026-09-26 | 132.2 | 145.1 | 136.1 | 1.098x | 1.02x | 2.61x |

\* Owner earnings = operating cash flow − capital spending.

\** Cash conversion = operating cash flow ÷ net income.

The SEC output also shows that Apple’s ROE was at least 15% and owner earnings were positive in every listed year. Owner earnings grew from $111.4B in FY2022 to $136.1B in FY2026, but the series is not smooth: FY2025 owner earnings were $98.8B and cash conversion slipped just below 1.00x.

## Strongest shared signal: cash-quality resilience

Use a filing-based **Cash-to-Conviction State** rather than price data or a generic recommendation.

### Corporate signal

Calculate:

```text
cash_conversion = operating_cash_flow / net_income
owner_earnings = operating_cash_flow - capital_spending
```

Suggested state rules:

| State | Rule | Portfolio consequence |
|---|---|---|
| Green | Cash conversion is at least 1.00x and latest owner earnings are at least the three-year median. | AAPL satellite may use its full maximum weight. |
| Amber | One or both standard known cash-quality rules fail without a Red trigger. | Cut the AAPL maximum weight in half and require committee review. |
| Red | Cash conversion is below 0.95x, or owner earnings are below the three-year median for two consecutive fiscal years. | Set AAPL maximum weight to 0%; defer the investment action. |
| Not known | Any required input is absent. | Do not estimate; set AAPL maximum weight to 0% and defer. |

Under this proposed rule, FY2026 is **Green**: cash conversion is 1.098x and owner earnings of $136.1B exceed the FY2024–FY2026 median of $108.8B.

## Important tension: why cash quality cannot stand alone

The same latest 10-K reports a current ratio of only 1.02x and liabilities/equity of 2.61x. The latest cash-quality state is positive, but the leverage screen fails a 2.00x liabilities/equity limit.

That gives the Capstone its useful cross-component contradiction:

```text
Corporate cash-quality state: Green
Balance-sheet leverage flag: Review
Integrated decision: Pilot only; do not treat cash generation as proof that all balance-sheet risk is absent.
```

This tension is more defensible than saying “Apple is good” from one ratio. The system must explain why it permits a bounded allocation while still requiring a leverage review.

## Investment-component design

Reuse the Project 2 portfolio engine, then add an AAPL satellite sleeve with a hard cap. Keep BIL, IEF, LQD, and ACWI as the diversified core.

Suggested allocation contract:

```text
Green cash-quality state  → AAPL maximum = 10% of the portfolio
Amber cash-quality state  → AAPL maximum = 5% of the portfolio
Red or not known state    → AAPL maximum = 0%; amount stays in BIL until review
```

The app should show both:

- the diversified core allocation; and
- the capped Apple satellite allocation, including exactly which corporate signal set its cap.

Do not promise that Apple should receive 10% now. The existing Project 2 constraints, the added AAPL price/return data, and the signal state must calculate the actual recommended weight.

## Load-bearing AI component

Create an **Apple filing-risk memo guard** rather than letting AI choose an allocation.

1. Code prints the filing facts, computed cash-quality state, leverage flag, allocation cap, and the allowed decision labels.
2. The AI receives only that printed packet and writes a short committee explanation of the cash-quality/leverage tension.
3. A number guard flags every number in the memo that the code did not print.
4. Challenge the AI with one deliberately unsupported claim or missing fact. Record whether you reject, correct, or qualify it, and why.

The AI explains the tradeoff in language; code owns the financial calculations, signal state, constraints, and allocation cap.

## Capstone validation plan

### Cross-component test

Test the shared state contract:

```text
If cash-quality inputs are missing or not found,
then AAPL maximum weight must be 0% and the system decision must be Defer.
```

This tests whether the investment component fails safely rather than making up a corporate result.

### Contradiction test

Show that the cash-quality gate is Green while the leverage screen is Review. Verify that the integrated recommendation remains a bounded pilot rather than treating a cash-quality pass as unconditional approval.

### Completed Locked Changed-Input Record

The final AI-off test changed annual portfolio cost from 0 to 375 basis points while holding the FY2026 Green state, 10% AAPL cap, and all-history return window fixed. The prediction-only commit preceded the run. The actual result remained feasible and kept the same action/verdict, while BIL moved from 70% to 20%, ACWI moved from 20% to 70%, and volatility rose from 4.98% to 12.11%. The complete record is in `docs/validation-and-ai-use.md`.

## Proposed committee ask

> Approve a monitored pilot of the integrated system, not an unconditional Apple allocation. Permit an Apple satellite only within the cap set by the latest validated cash-quality state; require committee review whenever the leverage flag is Review, the cash-quality state weakens, or a required 10-K fact is not known.

## Sources

- SEC EDGAR company facts: <https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json>
- SEC company ticker/CIK file: <https://www.sec.gov/files/company_tickers.json>

## Resolved build decisions

1. The core remains BIL/IEF/LQD/ACWI with a guarded standalone AAPL satellite sleeve.
2. The documented design caps are Green 10%, Amber 5%, and Red/Not known 0%.
3. Green cash quality plus Review leverage produces `COMMITTEE REVIEW` for the investment action and `APPROVE FOR MONITORED PILOT` for the system verdict.
4. The exact bounded AI prompt, accepted response, rejected challenge, and number guard are retained in `docs/validation-and-ai-use.md`.
