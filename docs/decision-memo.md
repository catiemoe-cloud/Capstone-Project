# Decision Memo — Apple Cash-to-Conviction Gate

Built with **Codex (GPT-5.6-Terra medium)** for coding, research organization, debugging, and documentation drafting; the analysis and decision are mine. Education, not investment advice.

**To:** Buy-side investment committee  
**Horizon:** 3–5 years, with quarterly monitoring  
**Run boundary:** December 9, 2026; Apple fiscal year ended September 26, 2026; 59 monthly returns from October 2021 through September 2026; zero stated annual portfolio cost.

## Committee ask

Approve the system for a **monitored pilot**, while requiring a committee review before any AAPL implementation. The committee permission range is **0% to 10% as a standalone AAPL sleeve**, subject to holdings look-through and the state-derived cap. The app tests both endpoints; its default lowest-volatility candidate requests the 10% endpoint. It does not order a purchase and it does not claim that historical returns are forecasts.

## Corporate evidence and shared input

Apple’s retained FY2026 SEC 10-K facts report $132,175M net income, $145,097M operating cash flow, and $9,041M capital spending. The application calculates owner earnings of $136,056M and cash conversion of 1.098x. Owner earnings exceed the median of the FY2024–FY2026 owner-earnings values ($108,807M), so the cash-quality state is **Green**.

That Green state is the direct corporate-to-investment handoff: it permits, but does not require, an AAPL candidate allocation up to 10%. If a required 10-K fact is missing, the state becomes `Not known`, the AAPL cap becomes 0%, and the action becomes `DEFER`; the system never estimates a missing fact.

The same filing creates an important limit. Apple’s current ratio is 1.02x and liabilities/equity is 2.61x. The latter is above the app’s disclosed 2.00x leverage-review threshold. Cash generation therefore supports a bounded candidate sleeve, not unconditional approval.

## Investment result

With the Green 10% AAPL cap, the lowest-volatility feasible portfolio at the stated constraints is 70% BIL, 0% IEF, 0% LQD, 20% ACWI, and 10% AAPL. Its historical net-return estimate is 6.80% and its annualized volatility is 4.98%. It passes all displayed checks: full allocation, long-only, 6.5% historical net-return target, 10% BIL minimum, 70% maximum sleeve, and the 10% AAPL cap.

The permission endpoints are both tested rather than simply stated: 0% standalone AAPL produces 60% BIL / 40% ACWI with a 6.69% historical net-return estimate and 6.03% volatility; 10% standalone AAPL produces the displayed 6.80% / 4.98% result. These are scenario calculations, not forecasts or an instruction to select the higher endpoint.

The 36-month window produces 70% BIL, 15% IEF, 0% LQD, 5% ACWI, and 10% AAPL. The largest allocation change is IEF +15 percentage points. It does not meet the app’s 25-point window-review threshold; the current review is driven by leverage, not a hidden fixed headline.

## Cost breakpoint and state sensitivity

The app separately searches annual costs from 0 to 500 basis points in disclosed 25-basis-point increments. Under the actual FY2026 Green state and full 10% AAPL cap, the last feasible point is **400 bps** and the first infeasible point is **425 bps**. This is a discrete grid result, not a claim about the untested interval between those points. At the first infeasible point, the system defers instead of selecting a mandate-breaking portfolio.

The state-by-cost sensitivity makes the corporate handoff visible without inventing alternate Apple facts. At 0 bps, the Green/10% cap result is feasible at 6.80%, the Amber/5% cap result is feasible at 6.75%, and the Red/Not known/0% cap result is feasible at 6.69%. On the same grid, their last feasible costs are 400 bps, 325 bps, and 225 bps, respectively. Red/Not known still produces a system `DEFER` regardless of whether a non-AAPL portfolio could meet the portfolio rules; feasibility does not override the corporate gate.

## Mandate rationale and limitations

The 6.5% target is an educational design parameter retained from Project 2’s 2.5% inflation-planning assumption plus a 4.0-point real-return objective. The 10% BIL minimum is a liquidity reserve, the 70% cap limits concentration, and five-point increments make the constrained search inspectable. They are committee design choices, not Apple filing facts or client-specific suitability claims.

The app uses historical monthly adjusted-close returns, arithmetic-average annualization, a five-point search grid, and a retained price snapshot. It does not forecast returns, establish taxes or trading costs, or determine investor suitability. The prior Project 1 valuation value of $131.61 and recorded $337 price are not used because they are dated September 17, 2026 valuation context rather than current price evidence for this filing-based decision.

The 10% cap is a standalone AAPL sleeve cap, not a total issuer-exposure cap. ACWI can hold Apple, and the app does not estimate ACWI’s current Apple constituent weight. The committee must obtain holdings look-through before implementation and treat the result as an intentional active Apple tilt.

## Reversal and monitoring conditions

- `Amber` cash quality cuts the maximum AAPL candidate allocation to 5% and requires review.
- `Red` or `Not known` cash quality sets AAPL to 0% and defers the action.
- A 25-point or larger base-to-window sleeve shift requires committee review.
- A no-feasible-portfolio result defers the action rather than raising an application error.
- The cost breakpoint is rechecked whenever the filing state or return-estimation window changes; the current FY2026 Green result is 400 bps feasible / 425 bps infeasible on the disclosed grid.
- A new valid annual filing must refresh the cash-quality and leverage calculations before the committee relies on the prior state.

The visible executed evidence is in [outputs/visible_output.md](../outputs/visible_output.md). Primary corporate source: [SEC EDGAR Apple company facts](https://data.sec.gov/api/xbrl/companyfacts/CIK0000320193.json).
