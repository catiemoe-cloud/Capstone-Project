# FIN 439 Capstone — Requirements and Build Roadmap

## Source reviewed

This brief was extracted on December 7, 2026 from the course repository at commit `ba2bc0d`, primarily:

- `projects/capstone-integrated-financial-analysis-system.md`
- `projects/major-project-student-checklist.md`
- `PROJECT-SUBMISSION-ARCHITECTURE.md`
- `lessons/week-15/student-handout.md`
- `lessons/week-15/studio-1-interface-audit.md`
- `lessons/week-15/studio-2-cold-review.md`
- `lessons/week-16/capstone-submission-week.md`

The due date and point value are controlled by the Brightspace assignment header and are not stated in the repository.

## Capstone decision

Build one locally runnable Python web app that combines:

1. A corporate-finance component, such as valuation, operating drivers, credit, or downside analysis.
2. An investment component, such as mandate, allocation, signal, scenario risk, or monitoring.

At least one material input must pass between the two components. The app must not be a new unrelated third system: it should reuse and repair work from Project 1, Project 2, or the Weeks 13–14 robo-advisor work.

The system must make two recommendations:

1. The finance or investment **action**, with conditions.
2. Whether the committee should **approve, revise, defer, or reject the system for decision use**.

## Non-negotiable system requirements

- A stranger can run the app from the README without help.
- State the intended user, decision horizon, objective, universe, assumptions, constraints, and output units.
- Include two genuinely connected components and disclose what was reused and what was repaired.
- Include one load-bearing generative-AI component that code alone cannot do.
  - Name its file and function in the manifest.
  - Guard its output.
  - Keep one documented instance where its output was challenged or corrected.
  - If the Purdue GenAI Studio API is unavailable, use the manual protocol: exact prompt, pasted output, and independent validation.
- Create one complete Locked Changed-Input Record: student-authored AI-off prediction, Git commit before the run, exact old/new values and units, actual result, action effect, and diagnosis if the prediction misses.
- Run one cross-component test that exposes either a contradiction between components or a shared-input failure.
- Include a clear action range, key limits, conditions, monitoring, reversal triggers, and what the system cannot establish.

## AI rule

AI is allowed from the start of the Capstone. The exception is the Locked Changed-Input prediction and run: those steps must be done with AI closed and committed before execution.

Open the README, decision memo, launch-post draft, and each video with both statements:

1. Which AI was used and for what.
2. The analysis and decision are mine; education, not investment advice.

## Required repository contents

Use this as the planned clean structure:

```text
Capstone project/
  README.md
  requirements.txt
  app.py
  [corporate component source]
  [investment component source]
  [integration / AI-component source]
  data/
  outputs/
    visible_output.md
  docs/
    decision-memo.md
    validation-and-ai-use.md
    launch-post.md
    submission-manifest.md
    evidence-graph.csv
    interface-audit.md
    failure-budget.md
    cold-run.md
  transcripts/
    transcript-video-1.txt
    transcript-video-2.txt
    transcript-video-3.txt
```

If a credential is needed, include `.env.example` with empty variable names only. Never commit passwords, tokens, API keys, private data, or a populated `.env` file.

## Required written evidence

### README

- Committee decision and intended user.
- Setup and one-command run instructions.
- Repository map.
- Data sources, as-of dates, definitions, transformations, and known limitations.
- Location of visible executed output.

### Visible executed output

The reviewer must see the material inputs, as-of date, and finance result without running code.

### `docs/decision-memo.md`

- Decision and committee ask first.
- Action or allocation range, not false point precision.
- Evidence and as-of date.
- Material assumptions, sensitivities, risks, failure conditions, monitoring, and reversal triggers.
- Pointer to the named AI-use disclosure and validation checks.

### `docs/validation-and-ai-use.md`

- Sources and as-of boundaries.
- Tests and results.
- Named AI tool/model/version, task, disposition (`accept`, `modify`, or `reject`), and independent check.
- Guard and challenge/correction of the required generative-AI component.
- Complete Locked Changed-Input Record.
- Cross-component contradiction/shared-input test.
- Limitations and what the system cannot establish.

### `docs/launch-post.md`

About 800 words. This is a Substack-ready product story; publication is optional and not graded.

### Working evidence retained in `docs/`

- **Evidence graph:** one row per material committee claim, with claim, decision use, component, source/as-of, convention/units, calculation/output, test/result, owner, and reversal trigger.
- **Interface audit:** entity/ticker, date/as-of, currency/scale, unit/sign, frequency/annualization, price basis, scenario definition, portfolio weight, data/model version, and ownership at every component handoff.
- **Failure budget:** exactly three failure modes most likely to reverse the decision, their decisive tests, response, and owner.
- **Cold run:** environment, command, elapsed time, first failure, repair/limitation, and visible-output location.

## Videos and transcripts

All videos must be separate YouTube links, Unlisted or Public, never Private, with captions enabled, corrected transcripts, and a small face-on-camera view.

| Video | Maximum | Purpose |
|---|---:|---|
| Video 1 | 6:00 | How the system was built with AI; one AI output checked; why the conclusion changed or held. |
| Video 2 | 10:00 | Code/data architecture, financial logic, reproducibility, highest-risk changed-input test, and one limitation. |
| Video 3 | 8:00 | Committee presentation that opens with the live app; action/range, evidence, assumptions, risks, triggers, and committee ask. |

Correct substantive finance terms, tickers, names, attribution, and material numbers in each transcript before submitting it.

## Manifest and Brightspace package

The final manifest must provide stable links for the repository, README, visible output, decision memo, validation record, three videos, three transcripts, launch-post draft, and AI-component file/function pointer. Include video titles, durations, timestamp indices, repository/access confirmation, and optional deployment status.

Attach the same Markdown files used in the repository to Brightspace. The final package also needs the repository URL and the three YouTube URLs.

## Build sequence

1. **Choose the integration.** Identify the corporate component, investment component, shared input, intended user, committee action, and system-level approval/revise/defer/reject decision.
2. **Reuse before rebuilding.** Copy only needed Project 1/Project 2 source and data into this folder. Record the reused component and planned repair.
3. **Write the contracts.** Create the evidence graph and interface audit before connecting components. Define units, dates, sources, and expected direction of the shared input.
4. **Build the minimum end-to-end path.** Corporate output flows into investment logic and changes a visible decision or scenario result.
5. **Add the AI component.** Implement output guardrails, log the prompt/output or API call, challenge one result, and record the independent check.
6. **Run validation.** Do the AI-off Locked Changed-Input Record and cross-component contradiction/shared-dependency test.
7. **Add reviewer evidence.** Create visible output, cold-run log, failure budget, decision memo, launch post, and manifest.
8. **Record last.** Reconcile all numbers and dates across the app, output, memo, validation record, videos, and transcripts before recording.
9. **Cold review.** Verify all links from a logged-out browser or second account and confirm the Brightspace receipt after submission.

## Resolved implementation decisions

| Required decision | Final Capstone implementation |
|---|---|
| Project 1 corporate component reused | Apple 10-K cash-flow analysis and filing-validation pattern; the stale Project 1 valuation/price comparison is excluded. |
| Project 2 investment component reused | Cautious-growth constrained portfolio search, mandate checks, retained monthly prices, and stress-testing approach. |
| Material shared input | Apple cash-quality state sets the maximum permitted standalone AAPL sleeve. |
| Intended user | Buy-side investment committee with a 3–5-year cautious-growth horizon and quarterly review. |
| Action and system verdict | `COMMITTEE REVIEW` for the bounded AAPL candidate; `APPROVE FOR MONITORED PILOT` for decision use under the documented conditions. |
| Load-bearing AI task | Bounded committee explanation in `ai_guard.py`, audited by `audit_numbers()` against a code-generated evidence packet. |
| Highest-risk shared-input / contradiction test | Missing cash-flow fact fails safe to 0% AAPL and `DEFER`; Green cash quality plus Review leverage requires committee review rather than unconditional approval. |

The completed AI-off 375-bp cost test, external cold run, and AI guard challenge are retained in `docs/validation-and-ai-use.md` and `docs/cold-run.md`.

## Provided course starter resources

The course repository includes `lessons/week-15/starter/capstone_audit.py` and `evidence_graph_template.csv`. The starter checks that evidence-graph rows contain the required structural fields; it does not replace finance judgment or semantic contradiction review.
