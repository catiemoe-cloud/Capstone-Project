# Submission Manifest

Built with **Codex (GPT-5.6-Terra medium)** for coding, research organization, debugging, and documentation drafting; the analysis and decision are mine. Education, not investment advice.

| Required item | Location | Status |
|---|---|---|
| Runnable app and setup | `README.md`, `app.py`, `requirements.txt` | Complete and locally tested |
| Corporate logic | `corporate.py`, `data/aapl_10k_facts.json` | Complete; source-backed |
| Investment logic | `portfolio_capstone.py`, `data/prices.csv` | Complete; source-backed |
| Decision memo | `docs/decision-memo.md` | Complete baseline |
| Validation and AI-use record | `docs/validation-and-ai-use.md` | Complete except for the student-only Locked Changed-Input Record |
| Evidence graph | `docs/evidence-graph.md`, `docs/evidence_graph.csv` | Complete baseline; update with final AI/cold-run evidence before submission |
| Interface audit | `docs/interface-audit.md` | Complete baseline |
| Failure budget | `docs/failure-budget.md` | Complete baseline |
| Feedback-prevention audit | `docs/feedback-prevention-audit.md` | Complete |
| Launch post | `docs/launch-post.md` | Draft ready; final link/publish choice pending |
| Visible executed output | `outputs/visible_output.md` | Complete default run |
| Automated checks | `test_capstone.py` | Complete; nine direct tests, including cross-component contradiction, cost breakpoint, and state-by-cost cap sensitivity |
| Cold-run evidence | `docs/cold-run.md` | Pending a clean reviewer run |
| Locked Changed-Input Record | `docs/validation-and-ai-use.md` | Pending student-authored AI-off prediction and executed result |
| AI component prompt/output/challenge | `docs/validation-and-ai-use.md`, `ai_guard.py` (`build_prompt`, `audit_numbers`), AI Memo Guard tab | Complete; exact prompt, accepted response, challenged response, audit result, and disposition retained |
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
