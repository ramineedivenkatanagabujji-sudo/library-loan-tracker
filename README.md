# Library Book Loan Tracking System

A requirements-to-acceptance-testing demonstration for a realistic college library workflow. This is a local command-line prototype, not a deployed service.

## Quick start
Requires Python 3.9+ with SQLite support; no pip packages required. Run from this directory:

```sh
python tracker.py borrow B001 M001
python tracker.py list
python tracker.py return B001
python -m unittest -v
```

Use `python tracker.py --db another.db list` to select a different database. On systems where Python is named `python3`, substitute that command. The default database is created automatically.

## Repository contents
- [REQUIREMENTS.md](REQUIREMENTS.md): stakeholder, problem, scope, requirements, assumptions, sources and measurable acceptance criteria.
- [tracker.py](tracker.py): implementation.
- [test_tracker.py](test_tracker.py): automated end-to-end acceptance tests using temporary databases.
- [evidence/test-results.txt](evidence/test-results.txt): actual test execution output (six passed).
- [evidence/environment.txt](evidence/environment.txt): tested runtime versions.

## Limitations
This prototype tracks active loans only. It does not implement a book catalog, member verification, authentication, fines, due dates or historical reporting. Use synthetic IDs; do not upload real library records. No stakeholder interviews were conducted. The scenario and business rules are proposed assumptions, not claims about a particular college.
