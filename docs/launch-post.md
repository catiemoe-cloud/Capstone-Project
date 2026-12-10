# Launch Post — Apple Cash-to-Conviction Gate

Built with **Codex (GPT-5.6-Terra medium)** for coding, research organization, debugging, and documentation drafting; the analysis and decision are mine. Education, not investment advice.

## A corporate filing signal that actually changes a portfolio constraint

My Capstone is the Apple Cash-to-Conviction Gate. It combines the Apple corporate-finance work from Project 1 with the transparent cautious-growth portfolio process from Project 2. The goal is not to make a generic dashboard or ask an AI whether Apple is a buy. The application asks a narrower committee question: may Apple be considered as a capped satellite sleeve in a cautious-growth portfolio, given the most recent validated annual filing evidence?

The link between the two sides is material. Apple’s 10-K cash-quality state determines the maximum AAPL allocation that the portfolio engine may request. If the filing evidence is strong, the cap can be 10%. If the evidence is mixed, the cap falls to 5%. If evidence is Red or a required filing fact is not found, the cap becomes 0% and the app defers the action. The portfolio cannot silently invent a corporate result.

## Filing evidence

The corporate module uses retained annual SEC EDGAR facts for Apple from fiscal 2022 through fiscal 2026. It calculates cash conversion as operating cash flow divided by net income, and owner earnings as operating cash flow less capital spending. For FY2026, Apple reported $145,097 million in operating cash flow, $132,175 million in net income, and $9,041 million in capital spending. That produces 1.098x cash conversion and $136,056 million of owner earnings.

Those figures create a Green cash-quality state under the app’s disclosed rules. However, Apple’s FY2026 liabilities/equity ratio is 2.61x, above the app’s 2.00x leverage-review threshold. This disagreement is the useful part of the project. The application does not convert a strong cash-flow result into “buy Apple.” It allows a bounded candidate allocation while displaying a separate leverage review. The committee can see exactly why the system’s investment action is Committee Review even when its system verdict is Approve for Monitored Pilot.

## Portfolio result

The investment module reuses the Project 2 approach: monthly adjusted-close data, arithmetic-average annual return estimates, sample volatility, a transparent five-point allocation search, a 10% BIL liquidity floor, and a 70% concentration cap. The default run uses 59 monthly returns from October 2021 through September 2026 and no stated annual cost. With the FY2026 10% AAPL maximum, the lowest-volatility feasible result is 70% BIL, 20% ACWI, and 10% AAPL. Its historical net-return estimate is 6.80%, and its annualized volatility is 4.98%.

The 10% AAPL cap is a standalone sleeve cap, not a complete total-Apple exposure measure. ACWI can also hold Apple, and this app does not estimate ACWI’s current constituent weight. That means the committee must obtain holdings look-through before implementation and view the separate AAPL sleeve as an intentional active Apple tilt.

Those are not forecasts. They are reproducible historical calculations. The app makes that distinction repeatedly because the final decision depends on a design contract and a stated time boundary, not on a claim that historical averages will repeat.

The application also tests the latest 36 monthly returns. That window shifts the selected portfolio to 70% BIL, 15% IEF, 5% ACWI, and 10% AAPL. The largest change is IEF increasing by 15 percentage points. That is smaller than the project’s 25-point committee-review threshold. The current committee review is therefore traceable to the leverage screen, not a fixed headline or a trigger that was already breached before the decision began.

The upgraded Stress and validation view also identifies the net-of-cost breakpoint rather than only showing an extreme failure case. On the declared 25-basis-point grid, the FY2026 Green-state portfolio remains feasible through 400 basis points of annual cost and becomes infeasible at 425 basis points. A companion state-by-cost view applies the documented 10%, 5%, and 0% AAPL caps to the same price data. Their last feasible points are 400, 325, and 225 basis points. Those rows are sensitivity cases for the design rule, not invented claims about alternate Apple filings, and the Red/Not known case still requires Defer even if a non-AAPL portfolio could otherwise meet the historical target.

## Better failure handling

The project responds directly to feedback from my earlier work. Every material input has a data card with source, as-of boundary, formula, exclusions, and failure behavior. The older Project 1 price comparison is not mixed into this app because its September 2026 valuation date differs from the FY2026 filing and the retained portfolio price window. AAPL price data is separately sourced and retained alongside the existing Project 2 core data.

The app also has deliberate failure tests. First, removing operating cash flow in memory produces Not known, a 0% AAPL cap, and Defer. Second, the cost breakpoint test shows the Green portfolio is no longer feasible at 425 basis points; 500 basis points also produces no feasible portfolio. Instead of crashing or displaying a fixed Pilot headline, the application states that no portfolio meets the stated constraints.

## AI boundary

The app includes a manual generative-AI memo guard. Code creates a fixed evidence packet and a bounded prompt. A generative-AI system may explain the cash-quality and leverage tension, but it cannot calculate cash conversion, select a state, alter the AAPL cap, or bypass the portfolio constraints. After a response is pasted back into the app, the number guard flags any numeric claim that did not appear in the packet.

The validation record now retains the exact AI prompt, accepted response, number-audit result, and rejected challenge. It also retains a student-authored AI-off 375-bp cost prediction committed before the run, its actual allocation/risk result, and a successful external Windows cold run. Those checks matter because the goal is not just to show that the app runs; it is to show that its decision process remains traceable when data or assumptions change.
