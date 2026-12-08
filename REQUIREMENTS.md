# Software requirements and acceptance criteria

## 1. Stakeholder and problem
Primary stakeholder: college librarian responsible for accurate circulation records. Operational user: library staff member issuing and receiving books. Indirect beneficiary: student borrowing books.

Scenario: a small college library using a manual register needs a simple way to know which physical copies are currently on loan. Manual records can permit duplicate entries or make it difficult to identify current availability. This is a realistic illustrative scenario, not a verified observation of a named institution. The goal is to prevent duplicate active loans and preserve current loan records across restarts.

## 2. Scope and interfaces
Inputs: operation (borrow, return, list), book-copy ID (borrow/return), member ID (borrow), optional database path. IDs are strings of 1–20 uppercase ASCII letters, digits or hyphens. Book IDs identify individual copies rather than titles.

Outputs: confirmation on successful borrowing/return, sorted active loan listing or an empty-state message, diagnostic on rejected operations. Successful operations exit 0; business-rule and ID validation errors exit 1. Malformed command syntax is handled separately by argparse.

Constraints: Python standard library only; SQLite local file; offline operation; no deployment. Single trusted staff workflow on a local computer; no authentication or personal names. No guarantee of multi-user production readiness. Database contains active loans only.

## 3. Functional requirements and traceable acceptance criteria

| Requirement | Acceptance ID | Given / When / Then (measurable) | Automated test |
|---|---|---|---|
| FR-01 Record a loan | AC-01 | Given empty storage, when B1 is borrowed by M1, then exit 0, print `Borrowed B1 by M1`, and list exactly `B1 M1`. | test_ac01_borrow |
| FR-02 Prevent duplicate active loans | AC-02 | Given B1 is loaned to M1, when B1 is requested by M2, then exit 1, report `Book already on loan`, and list only `B1 M1`. | test_ac02_duplicate |
| FR-03 Return a book | AC-03 | Given B1 is loaned, when returned, then exit 0, print `Returned B1`, show no active loans, and allow a new loan to M2. | test_ac03_return_and_reborrow |
| FR-04 Reject invalid returns | AC-04 | Given only B1 is loaned, when returning B2, then exit 1, report `No active loan`, and retain exactly `B1 M1`. | test_ac04_unknown_return |
| FR-05 Validate IDs | AC-05 | Given empty storage, reject each of five invalid values (empty, lowercase, space, 21 characters, SQL-like punctuation) in either ID with exit 1. Accept a 20-character uppercase ID and list only that valid loan. | test_ac05_validation |
| FR-06 Persist and list loans | AC-06 | Given B2 and then B1 are borrowed in separate processes, two subsequent independent list processes must each exit 0 and return exactly two lines in order B1 M1, B2 M2. | test_ac06_persistence_and_order |

## 4. Nonfunctional requirements
- NFR-01 Data integrity: enforce one active loan per physical copy using a database primary key; AC-02 verifies observable behavior.
- NFR-02 Maintainability: use Python standard-library modules and provide a reproducible test command; verified by successful execution without third-party packages.
- NFR-03 Durability: retain committed active loans across process exits; AC-06 verifies this.

## 5. Assumptions and supporting evidence
| Assumption / decision | Rationale and evidence |
|---|---|
| Staff know valid copy and member IDs. | Proposed scope assumption to avoid building a catalog and identity system. Requires librarian confirmation before real use. |
| One physical copy can have at most one active borrower. | Proposed circulation business rule. SQLite primary key enforces uniqueness. Python sqlite3 documentation [S2] supports the implementation mechanism, not the business policy. |
| IDs use 1–20 uppercase characters, digits or hyphens. | Project-specific format chosen for predictable testing; OWASP [S1] supports validating syntax and business meaning, but does not prescribe this length. |
| Local SQLite file is sufficient. | Assumed single-workstation, offline workflow. Python sqlite3 documentation [S2] describes the database interface, parameter binding and transactions. Production concurrency and backup policies are not evaluated. |
| Active loans only; no authentication or due dates. | Explicit scope decision to keep the prototype small. Requires stakeholder validation before production use. |

## 6. Sources
- S1: OWASP, Input Validation Cheat Sheet. https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html — supports syntactic and semantic validation.
- S2: Python Software Foundation, sqlite3 documentation. https://docs.python.org/3/library/sqlite3.html — supports SQLite persistence, parameterized queries and transaction handling.
- S3: Local automated test execution, [test results](evidence/test-results.txt) and [runtime versions](evidence/environment.txt). This is implementation evidence, not evidence of stakeholder interviews or field validation.

## 7. Acceptance decision
All six automated acceptance tests passed in the recorded environment. This demonstrates the specified prototype behavior only; actual stakeholder sign-off, production security, backup/recovery and load testing remain outside scope. Reproduce with `python -m unittest -v` from the repository root.
