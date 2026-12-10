# Capstone Formulation — Apple Cash-to-Conviction Gate

**Status:** verified design baseline. The runnable implementation, executed output, and current validation status are now documented in `README.md`, `outputs/visible_output.md`, and `docs/validation-and-ai-use.md`. This file preserves the original design rationale; where it differs from an executed artifact, the executed artifact controls.

Built with AI help for research organization and drafting; the analysis and decision are the student's. Education, not investment advice.

## Final problem statement

A buy-side investment committee needs a repeatable way to decide whether Apple may be considered for a small satellite allocation inside its cautious-growth portfolio. A high reported cash-flow number alone should not create an automatic allocation, especially when liquidity or leverage screens signal a separate concern.

The application produces two distinct outputs:

1. **Investment action:** allow a bounded AAPL satellite candidate, require committee review, or block AAPL at 0%.
2. **System verdict:** approve for a monitored pilot, revise, defer, or reject the system for committee use.

## 1. Project 1 corporate component to reuse

Reuse and refactor the Apple corporate-finance workflow in `project-1/src/apple_fcff_model.py`:

- its Apple-specific filing-based operating and cash-flow structure;
- its finance validation pattern (`validate`, balance-sheet tie, and cash-flow tie); and
- its FCFF/valuation output as a dated **context card**, not as a current-price recommendation.

The Project 1 base value of **$131.61 per share** and the recorded **$337.00** price are dated September 17, 2026. They are historical context only, and the Capstone does not use that old price to make a current allocation decision.

The load-bearing corporate signal will instead use reported annual 10-K facts:

```text
cash conversion = operating cash flow / net income
owner earnings = operating cash flow - capital spending
```

This preserves the Project 1 cash-flow focus while avoiding an unsupported or mixed-date valuation call.

## 2. Project 2 investment component to reuse

Reuse the cautious-growth portfolio engine in `project-2/portfolio.py` and the decision-dashboard patterns in `project-2/app.py`:

- monthly-return estimates and correlations from `estimate_from_monthly_prices`;
- transparent five-percentage-point constrained search in `search_project2_mix`;
- mandate checks in `evaluate_mandate`;
- the BIL liquidity floor, 70% single-sleeve limit, 6.5% historical net-return target, window stress, action card, and visible-output artifact.

The current Project 2 UI rejects any CSV other than exactly `BIL`, `IEF`, `LQD`, and `ACWI`. The Capstone must explicitly refactor that check to accept an AAPL column and add a separate AAPL cap check. This is required work, not a claim that the old app already supports Apple.

## 3. Material shared input

```text
Apple 10-K cash-quality state -> maximum permitted AAPL satellite weight
```

The corporate module owns the state calculation. The investment module cannot select a positive AAPL weight unless the state permits it.

| Corporate state | Rule using verified filing fields | Investment consequence |
|---|---|---|
| Green | Cash conversion >= 1.00x **and** latest owner earnings >= median owner earnings for the most recent three fiscal years, including the latest year | AAPL cap = proposed 10%; leverage review may still require a committee review. |
| Amber | One or both standard known cash-quality tests fail without a Red trigger | AAPL cap = proposed 5%; committee review required. |
| Red | Cash conversion < 0.95x, or owner earnings below the median of the most recent three fiscal years for two consecutive years | AAPL cap = 0%; defer the investment action. |
| Not known | A required filing input is absent | AAPL cap = 0%; do not estimate; defer the investment action. |

The 10% and 5% values are design constraints to be documented and tested; they are not facts claimed to come from Apple’s filing.

## 4. Verified Apple 10-K evidence

The following facts were downloaded from the SEC EDGAR company-facts endpoint on December 9, 2026 by the existing annual-10-K script. The script uses only 10-K annual facts, chooses the latest filing for a duplicated period, and prints values in USD millions.

| Fiscal year end | Net income | Operating cash flow | Capital spending | Owner earnings | Cash conversion |
|---|---:|---:|---:|---:|---:|
| 2022-09-24 | 99,803 | 122,151 | 10,708 | 111,443 | 1.224x |
| 2023-09-30 | 96,995 | 110,543 | 10,959 | 99,584 | 1.140x |
| 2024-09-28 | 93,736 | 118,254 | 9,447 | 108,807 | 1.262x |
| 2025-09-27 | 112,010 | 111,482 | 12,715 | 98,767 | 0.995x |
| 2026-09-26 | 132,175 | 145,097 | 9,041 | 136,056 | 1.098x |

FY2026 meets the proposed Green cash-quality rule: 1.098x cash conversion is at least 1.00x, and $136,056M owner earnings exceed the FY2024–FY2026 median of $108,807M.

### Verified competing balance-sheet signal

FY2026 current assets are **$173,857M**, current liabilities are **$169,915M**, total liabilities are **$292,455M**, and equity is **$112,093M**. Therefore:

- Current ratio = **1.02x**.
- Liabilities / equity = **2.61x**.

The existing Burry-style screen fails the proposed no-more-than-2.00x liabilities/equity condition. That is a documented design tension, not a reason to overwrite the cash-quality calculation.

**Source:** [SEC EDGAR Apple company facts](https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json), Apple Inc. CIK 0000320193. Tags: `NetIncomeLoss`, `NetCashProvidedByUsedInOperatingActivities`, `PaymentsToAcquirePropertyPlantAndEquipment`, `AssetsCurrent`, `LiabilitiesCurrent`, `Liabilities`, and `StockholdersEquity`.

## 5. Intended user / committee

The intended user is the **same buy-side investment committee named in Project 1**, using the cautious-growth mandate documented in Project 2. The system supports a committee decision; it does not place a trade and does not establish personal suitability.

## 6. Action and system-level verdict the app evaluates

The app evaluates this action:

> May the committee include AAPL as a capped satellite sleeve in the cautious-growth portfolio, given the latest validated 10-K cash-quality state and the portfolio mandate?

The executed FY2026 evidence outcome is:

- **Investment action:** `COMMITTEE REVIEW` of a bounded AAPL candidate; a Green cash-quality result permits the engine to consider AAPL up to the documented cap, but does not force a purchase or a positive allocation.
- **System verdict:** `APPROVE FOR MONITORED PILOT`, because filing provenance, cross-component tests, and the AAPL price-data boundary pass. Missing corporate data or an infeasible portfolio produces `DEFER`, not a recommendation built on missing data.

The leverage flag is intentionally a reason for review rather than an automatic override of the separate cash-quality state.

## 7. Load-bearing generative-AI task

Use a bounded **filing-risk memo guard**:

1. Code prints a fixed evidence packet: facts, tags, formulas, cash-quality state, leverage flag, AAPL cap, portfolio checks, and permitted decision labels.
2. The AI writes a short committee explanation of the cash-quality / leverage tension using only that packet.
3. Code audits each number in the memo against printed values and flags unsupported numbers.
4. The student challenges one unsupported or overconfident AI conclusion and records the rejection, correction, or qualification.

This is load-bearing because the committee needs an intelligible explanation of conflicting signals; code alone cannot write that judgment. It is bounded because AI cannot calculate the state, choose thresholds, bypass a cap, or introduce an unprinted number.

## 8. Highest-risk shared-input / contradiction test

The highest-risk shared-input test is the **cash-quality handoff failure**:

```text
Required Apple 10-K cash-flow fact is not found
-> corporate state must be Not known
-> AAPL maximum weight must be 0%
-> investment action and system verdict must be Defer
```

This proves that missing corporate evidence cannot silently turn into a portfolio allocation.

The required contradiction test is also explicit:

```text
FY2026 cash-quality state = Green
FY2026 liabilities/equity = 2.61x > proposed 2.00x review threshold
-> bounded committee review, not unconditional approval
```

## Build boundaries

- Reported 10-K values, formulas, and calculated states must be separated visually from design thresholds and future return estimates.
- AAPL monthly price history must be sourced, dated, and recorded before it enters the Project 2 return estimator. Do not invent an AAPL return series.
- The completed AI-off Locked Changed-Input Record is retained in `docs/validation-and-ai-use.md`: a 375-bp annual-cost test was predicted and committed before the run, then recorded with its actual allocation, volatility, and decision effect.
