# Cold-Run Record

## External reviewer run — successful

- Reviewer: external peer reviewer
- Access route: I emailed the public Capstone repository link to the reviewer.
- Date and approximate time: Thursday, December 10, 2026, approximately 12:30 PM
- Environment: Windows computer; followed the Windows PowerShell instructions in the README.
- Starting commit hash: not recorded by reviewer.
- Run sequence: cloned the repository, created and activated the Python virtual environment, installed `requirements.txt`, and started the app with the README’s Windows command sequence. The literal terminal transcript was not retained.
- Elapsed time to visible result: approximately two minutes to locate the README directions and complete the setup/run steps.
- First failure: none. No errors were reported.
- Repair or limitation: no repair was needed. The automated test command was not run during this cold run, so this record does not claim that the external reviewer independently observed the nine-test result.
- Visible result: the full Streamlit dashboard loaded. I observed the Portfolio decision, Apple 10-K evidence, Stress and validation, AI memo guard, and Data card and audit trail tabs on the reviewer’s screen.
- Interactive check: the reviewer increased the **Annual Portfolio Cost** input. The app recalculated and displayed updated portfolio values without error.
- Result: successful external cold run; the repository’s README instructions produced a working, interactive app on a Windows device.

This is an external successful cold run. The starting commit and literal terminal transcript were not retained and are explicitly marked as unavailable rather than reconstructed after the fact.

## Clean-clone portability check — developer verification

- Date: December 10, 2026
- Repository: `https://github.com/catiemoe-cloud/Capstone-Project.git`
- Fresh-clone location: a new temporary directory, separate from the development folder
- Commands verified after clone: `python test_capstone.py` and `python -m streamlit run app.py --server.headless true --server.port 8503`
- Result: all nine direct tests passed; Streamlit started successfully and reported a local URL.
- What this establishes: the repository contains all required retained data and does not depend on an absolute path from the development computer.
- Limitation: this is a developer portability check that supports, but does not replace, the external successful run above.
