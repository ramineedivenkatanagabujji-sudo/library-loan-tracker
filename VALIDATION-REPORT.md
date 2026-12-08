# Prototype validation report — Library Loan Tracker

## Objective and scope
Validate the existing Python/SQLite backend used by the Streamlit prototype against AC-01–AC-06 in REQUIREMENTS.md. Test normal circulation, invalid operations and data integrity. Tests use isolated temporary databases and fictional IDs; no live visitor data is modified. The source under test is the local prototype copy, not an independently verified GitHub revision.

## Validation plan and results
Run `python -m unittest -v` from the repository root. The original test_tracker.py exercises independent CLI processes and the additional test_validation.py exercises the shared run() function directly. Compare exact output, exit status, errors and stored records. Pass only when every assertion in a test succeeds.

| ID / test | Input and procedure | Expected | Actual | Status |
|---|---|---|---|---|
| AC-01 | Borrow B1 by M1 in empty DB; list | Exit 0; Borrowed B1 by M1; exactly B1 M1 | All three assertions satisfied | Pass |
| AC-02 | Borrow B1 by M1 then request B1 by M2 | Exit 1; Book already on loan; unchanged B1 M1 | Duplicate rejected and original loan retained | Pass |
| AC-03 | Borrow B1, return, list, reborrow by M2 | Returned B1; empty list; new B1 M2 loan | Expected outputs and exit codes matched | Pass |
| AC-04 | Borrow B1; return B2 | Exit 1; No active loan; B1 M1 retained | Error and unchanged record verified | Pass |
| AC-05 | Empty, lowercase, space, 21 characters, SQL-like punctuation in either ID; valid 20-character ID | All ten invalid requests rejected with exit 1; valid ID accepted; only valid loan remains | All assertions matched | Pass |
| AC-06 | Borrow B2 then B1; list twice in separate processes | Both lists exit 0 and show B1 M1 then B2 M2 | Both independent lists matched exactly | Pass |
| E-01 | Empty list; borrow and return B1; return again | Empty state; second return raises No active loan; no records | Expected error and empty state verified | Pass |
| E-02 | One-character ID, 20-character member ID, hyphens; accented and full-width letters, whitespace/newline, 21 characters | Valid boundaries accepted; all five invalid IDs rejected; two valid records only | All assertions matched | Pass |
| E-03 | Load B2/M2 and B3/M3 using backend; attempt both again with M9 | Two sorted rows; duplicate requests rejected; records unchanged | Both errors and original two rows verified | Pass |
| E-04 | Borrow B2 and B1 by M1; return B2 | Two independent loans sorted; B1 remains | Exact listings matched | Pass |
| S-01 | Compile app.py and tracker.py | Exit 0 | Exit 0 | Pass (syntax only) |

## Evidence and failure handling
See VALIDATION-EVIDENCE.txt for actual execution output: Python 3.13.5, SQLite 3.46.1, ten tests passed in 22.888 seconds. No functional backend failure was observed, so no backend code change was justified. Added four regression tests. Streamlit was unavailable locally; dependency installation could not find an available package in this environment. This blocks automated UI execution, not the backend tests. No browser test is claimed as passed. Syntax compilation is not a UI test.

## Browser validation checklist (not executed in this report)
Use the deployed app with fictional, unused IDs, or run `python -m pip install -r requirements.txt` then `streamlit run app.py` locally with a fresh database. Record actual output and screenshots separately if performed.

| Check | Expected | Actual/status |
|---|---|---|
| Borrow T101 by M101 | Confirmation and exactly one matching row | Not run |
| Borrow T101 by M102 | Duplicate error; original member unchanged | Not run |
| Return T101 then borrow by M102 | Row disappears, then new row appears | Not run |
| Return T101 twice after loan | Second return shows error | Not run |
| Submit lowercase or empty ID | Validation error; no new row | Not run |
| Borrow T103 and T102, refresh page | Both rows remain, sorted by book ID | Not run |
| Load sample data | B2/M2 and B3/M3 appear on fresh DB | Not run |

Clean up only the fictional test loans you created. Do not delete other visitors' records. If a chosen ID already exists, choose another unique fictional ID.

## Limitations and next steps
- Browser behavior, Streamlit widget rendering and actual hosted availability are not verified by the automated run.
- Local persistence across process exits passed; cloud filesystem persistence across host resets is not guaranteed.
- No authentication, real catalog/member lookup, loan history, backup/recovery or production load/security testing. The public demo shares records among visitors.
- Next: execute browser checklist, attach screenshots and observed results; add Streamlit AppTest tests when dependencies are available; use durable storage and authentication before real library use; obtain librarian feedback.

## Conclusion
All six original backend acceptance criteria and four additional backend validation tests passed. The prototype backend is accepted within its defined test scope; full UI and production readiness are not established.
