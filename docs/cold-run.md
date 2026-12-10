# Cold-Run Record

## External reviewer run — successful

- Reviewer: Allie Vinatieri
- Access route: I emailed Allie the public Capstone repository link.
- Date reported: December 10, 2026
- Starting commit hash: not recorded by reviewer.
- Exact command(s): Allie followed the README clone/setup/run instructions; the exact terminal text was not retained.
- Elapsed time to visible result: not recorded by reviewer.
- First failure: none reported.
- Repair or limitation: no repair was needed.
- Result: Allie successfully ran the Streamlit app from the shared repository without my assistance.

This is an external successful cold run. The omitted command, elapsed-time, and commit details are explicitly marked as not recorded rather than reconstructed after the fact.

## Clean-clone portability check — developer verification

- Date: December 10, 2026
- Repository: `https://github.com/catiemoe-cloud/Capstone-Project.git`
- Fresh-clone location: a new temporary directory, separate from the development folder
- Commands verified after clone: `python test_capstone.py` and `python -m streamlit run app.py --server.headless true --server.port 8503`
- Result: all nine direct tests passed; Streamlit started successfully and reported a local URL.
- What this establishes: the repository contains all required retained data and does not depend on an absolute path from the development computer.
- Limitation: this is a developer portability check that supports, but does not replace, Allie’s external successful run above.
