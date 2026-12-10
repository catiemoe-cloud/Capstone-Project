# Failure Budget — Three Decision-Reversing Risks

| Failure mode | Why it could reverse the decision | Decisive test | Required response | Owner |
|---|---|---|---|---|
| Required annual cash-flow fact is missing or mis-tagged. | The shared corporate state could wrongly allow AAPL exposure. | In-memory missing-operating-cash-flow probe: required result is Not known -> 0% AAPL -> Defer. | Do not estimate. Keep AAPL at 0%, refresh the filing source, and log the result. | Code and committee reviewer. |
| Different historical window changes the allocation materially. | The historical portfolio recommendation may be sensitive to the selected months. | Compare all 59 monthly returns with latest 36. Trigger review when any sleeve shifts 25 percentage points or more. | Hold implementation for committee review; report both allocations and reassess the mandate. | Committee. |
| Costs eliminate every feasible mix. | A historical gross-return-looking portfolio might fail once stated costs apply. | The disclosed 25-bp grid shows the FY2026 Green state is feasible through 400 bps and first infeasible at 425 bps; 500 bps also returns no feasible portfolio, not an app error. | Defer action. Do not present a pilot until a feasible, net-of-cost case is documented. | Code and committee. |

The standalone AAPL cap is a disclosed limitation, but it is not counted as a fourth failure-budget row: ACWI’s embedded Apple exposure is not calculated in the available data. The committee must obtain holdings look-through before implementation.
