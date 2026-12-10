# Submission Manifest

Built with **Codex (GPT-5.6-Terra medium)** for coding, research organization, debugging, and documentation drafting; the analysis and decision are mine. Education, not investment advice.

**Repository:** <https://github.com/catiemoe-cloud/Capstone-Project>  
**Branch:** `main`  
**Initial runnable-system commit:** `ad2275a837068bf926c6c286436997f8b61fc5a0` (the manifest links were added in the following commit)

| Required item | Location | Status |
|---|---|---|
| Runnable app and setup | [README](../README.md), [app](../app.py), [requirements](../requirements.txt) | Complete and locally tested |
| Corporate logic | [corporate.py](../corporate.py), [SEC snapshot](../data/aapl_10k_facts.json) | Complete; source-backed |
| Investment logic | [portfolio_capstone.py](../portfolio_capstone.py), [prices](../data/prices.csv) | Complete; source-backed |
| Decision memo | [decision-memo.md](decision-memo.md) | Complete baseline |
| Validation and AI-use record | [validation-and-ai-use.md](validation-and-ai-use.md) | Complete except for the student-only Locked Changed-Input Record |
| Evidence graph | [evidence graph](evidence-graph.md), [CSV](evidence_graph.csv) | Complete baseline; update with final cold-run evidence before submission |
| Interface audit | [interface-audit.md](interface-audit.md) | Complete baseline |
| Failure budget | [failure-budget.md](failure-budget.md) | Complete baseline |
| Feedback-prevention audit | [feedback-prevention-audit.md](feedback-prevention-audit.md) | Complete |
| Launch post | [launch-post.md](launch-post.md) | Draft ready; final link/publish choice pending |
| Visible executed output | [visible_output.md](../outputs/visible_output.md) | Complete default run |
| Automated checks | [test_capstone.py](../test_capstone.py) | Complete; nine direct tests, including cross-component contradiction, cost breakpoint, and state-by-cost cap sensitivity |
| Cold-run evidence | [cold-run.md](cold-run.md) | External successful Windows run by Allie Vinatieri; dashboard and cost-control recalculation observed; starting commit and literal terminal transcript not retained |
| Locked Changed-Input Record | [validation-and-ai-use.md](validation-and-ai-use.md) | Pending student-authored AI-off prediction and executed result |
| AI component prompt/output/challenge | [validation-and-ai-use.md](validation-and-ai-use.md), [ai_guard.py](../ai_guard.py) (`build_prompt`, `audit_numbers`) | Complete; exact prompt, accepted response, challenged response, audit result, and disposition retained |
| Video 1 and corrected transcript | `videos/` | Pending recording |
| Video 2 and corrected transcript | `videos/` | Pending recording |
| Video 3 and corrected transcript | `videos/` | Pending recording |
| Final repository and Brightspace links | Submission comments | Pending repository decision and upload |

## Final pre-submission checks

- Re-run `python3 test_capstone.py` and start the app using the README command.
- Compare every displayed number with `outputs/visible_output.md` after the final changes.
- Complete the student-only Locked Changed-Input Record with AI closed, commit before running it, then record actual output and decision effect.
- Obtain a cold run from a reviewer and record their exact command, time, outcome, and any repair.
- Create three face-on-camera videos with captions/transcripts and the required AI/ownership/education opening statement.
