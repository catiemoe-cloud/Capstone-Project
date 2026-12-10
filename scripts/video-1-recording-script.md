# Video 1 Recording Script — Build, AI Use, and Evidence Check

**Target duration:** 4–5 minutes (maximum 6:00)  
**Use after recording:** Replace this draft with a corrected verbatim transcript in `transcripts/transcript-video-1.txt`.

## 0:00–0:20 — Opening disclosure

**Show:** Your face on camera, then the repository README title.

**Say:**

> I built this Capstone with Codex, using GPT-5.6-Terra medium, for coding, research organization, debugging, and documentation drafting. The financial analysis and committee decision are mine. This is for education, not investment advice.

## 0:20–1:05 — What the system does

**Show:** README sections “Decision and intended committee” and “What I reused and repaired.”

**Say:**

> My project is called the Apple Cash-to-Conviction Gate. It answers a narrow committee question: may Apple be considered as a capped satellite sleeve inside a cautious-growth portfolio? Instead of treating Apple’s cash flow as an automatic buy signal, the app connects Apple’s 10-K cash-quality result to the maximum AAPL weight the portfolio engine is allowed to request.
>
> I reused two earlier course components. From Project 1, I reused Apple’s filing-based cash-flow analysis and validation mindset. From Project 2, I reused the cautious-growth portfolio search, mandate checks, stress testing, and retained monthly price data. I repaired the connection between them by making the corporate filing state control the AAPL allocation cap.

## 1:05–1:55 — What code owns versus what AI does

**Show:** `corporate.py`, then `portfolio_capstone.py`, then the AI Memo Guard tab in the running app.

**Say:**

> Code, not AI, calculates the financial result. The corporate module calculates cash conversion as operating cash flow divided by net income and owner earnings as operating cash flow minus capital spending. It assigns Green, Amber, Red, or Not known. That state sets the maximum AAPL sleeve: 10% for Green, 5% for Amber, and 0% for Red or Not known.
>
> The portfolio module then searches transparent five-percentage-point allocations subject to the return target, liquidity floor, concentration limit, cost, and AAPL cap. AI has a narrower job: it writes a plain-language committee explanation from a fixed evidence packet. It cannot choose an allocation, change a threshold, or calculate a filing metric.

## 1:55–3:05 — AI output check and challenge

**Show:** `docs/validation-and-ai-use.md`, “Generative-AI memo guard — completed manual protocol.” Scroll through the exact prompt, accepted response, and rejected response.

**Say:**

> I tested the AI output instead of assuming it was correct. The prompt gave the model only code-printed facts from the FY2026 run: 1.098x cash conversion, $136,056 million in owner earnings, 2.61x liabilities to equity, a 10% AAPL maximum, and the permitted action label of Committee Review.
>
> The accepted response used only printed numbers, and the numeric guard returned an empty list of unsupported values. I also challenged the guard with a response saying Apple should receive 15% and had $150,000 million of operating cash flow. The guard flagged both numbers. I rejected that response because 15% exceeds the 10% cap and the operating-cash-flow claim was not in the evidence packet.

## 3:05–4:10 — How the conclusion held up

**Show:** Running app, Committee decision cards and Apple 10-K evidence tab.

**Say:**

> The final FY2026 result is intentionally conditional. Apple’s cash conversion is 1.098x, so the cash-quality state is Green and the code permits a 10% AAPL candidate sleeve. But liabilities to equity are 2.61x, which is above the app’s 2.00x leverage-review threshold. That means the investment action is Committee Review, while the system verdict is Approve for Monitored Pilot.
>
> My conclusion did not become a blanket recommendation to buy Apple. The evidence supports a bounded, monitored candidate allocation with a separate leverage concern that the committee still has to review.

## 4:10–4:30 — Close

**Show:** README or decision memo.

**Say:**

> The main lesson from building this system is that AI can help explain an evidence packet, but the financial calculations, constraints, validation, and final committee judgment still need to be explicit and checkable.
