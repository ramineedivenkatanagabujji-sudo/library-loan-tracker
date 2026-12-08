# Library Loan Tracker — web prototype

## Goal and workflow
Extends the requirements in REQUIREMENTS.md for a college librarian. Open the app, enter a copy ID and member ID, borrow the copy, inspect the sorted active-loan table, and return the copy. Duplicate loans, unknown returns and invalid IDs generate visible errors. No catalog, authentication, due dates or real member data are in scope.

## Setup
Python 3.10+ recommended. In the repository directory:

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Open the local URL printed by Streamlit. Run `python -m unittest -v` for the original six acceptance tests. `LOAN_DB` optionally specifies a SQLite file path; otherwise the app creates `loans.db` alongside app.py.

## Sample data and documented demo
Use a fresh local database for reproducible results. The sample-data.csv file contains fictional copy/member IDs; enter them manually or use the sample button for B2/M2 and B3/M3.

| Step | Input | Expected visible outcome | Criteria |
|---|---|---|---|
| 1 | Borrow B1 / M1 | Borrowed B1 by M1; one active row | AC-01 |
| 2 | Borrow B1 / M2 | Book already on loan; original row unchanged | AC-02 |
| 3 | Return B1, then borrow B1 / M2 | Returned B1; empty table; then B1 M2 | AC-03 |
| 4 | Return B9 | No active loan for book; B1 M2 unchanged | AC-04 |
| 5 | Borrow lower / M1 | ID validation error; unchanged table | AC-05 |
| 6 | Load samples; refresh or restart local app | B1 M2, B2 M2, B3 M3 in order | AC-06 |

The table is an expected browser demo script, not a claim of browser execution. PROTOTYPE-TEST-RESULTS.txt contains actual backend test output and sample command-line output. The six original CLI criteria remain intact; the browser maps success/error output to visible banners and lists records in a table.

## Design choices and constraints
- Streamlit adds a concise form-based interface with minimal dependencies; the original CLI remains usable.
- Shared tracker.py implements validation and SQLite transactions; the database primary key prevents duplicate active loans, even across separate connections.
- Local SQLite retains committed rows across process restarts. On Streamlit Community Cloud local storage is not guaranteed across host replacement or redeployment. AC-06 is verified for a persistent local database path, not indefinite cloud storage. Production would require durable storage, authentication and authorization.
- Public prototype uses fictional IDs only; any visitor can modify shared demo records. No sensitive information should be entered.

## Deployment
1. Upload app.py, requirements.txt, sample-data.csv, PROTOTYPE.md and PROTOTYPE-TEST-RESULTS.txt into the existing public repository root, alongside tracker.py.
2. Visit https://share.streamlit.io/ and sign in, authorizing GitHub access.
3. Create app; choose the existing repository, branch main, entrypoint app.py. Choose an available app URL and deploy.
4. Open the generated HTTPS URL in a private browser, execute the demo steps, and submit the real URL with the repository URL. Deployment and public browser verification must be performed by the repository owner; they are not claimed by this package.

## References
- Original REQUIREMENTS.md and acceptance tests.
- Streamlit deployment: https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app/deploy
- Streamlit storage limitations: https://docs.streamlit.io/develop/concepts/connections/connecting-to-data
- Python sqlite3: https://docs.python.org/3/library/sqlite3.html
