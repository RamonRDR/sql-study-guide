# Specification

[English](specification.md) · [Português](specification.pt-BR.md) · [Español](specification.es.md)

Target v1.0.0, public MIT, guide ID `sql-study-guide`. Learners can model a relational schema, create it with integrity constraints, query, aggregate and join data, use subqueries, CTEs and window functions, modify data inside transactions, read execution plans and choose indexes, and access data safely from an application with parameterized queries and least privilege. Evidence for the Junior Python Backend path: relational persistence with integrity and useful queries for the inventory project. SQLite 3.35+ is primary and PostgreSQL 16+ secondary; Standard SQL is the conceptual baseline. No browser simulator, server-side learner SQL, AI grading or interviewer, paid service, mandatory Docker, Python, Git or Terminal, or modifications to existing guides.

Architecture: localized Markdown is the learning source; a structured manifest (Sprint 01D) describes stable `mNN.semantic-slug` IDs, order, objectives and prerequisites under the preliminary [contracts](contracts/README.md). A deterministic fictional inventory dataset, canonical SQL reference catalog (about 100 logical operations in 12 categories), assessment banks, schemas and validators evolve in their own sprints. Exercises are graded by deterministic result comparison on disposable databases; ordering only matters when the statement defines it. Trusted independent consumer, exact versions and external lock in Sprint 18; reject unsafe paths, missing/extra/modified content, duplicate JSON keys, symlinks/submodules, unsupported versions, invalid IDs and broken references. Never execute snapshot code; stage, validate, activate only approved pins; retain previous pin and test rollback. Mark unverified compatibility and distinguish evidence by engine, version and OS.

Extended: 160 quizzes (64/64/32), 30 SQL exercises (12/12/6), 60 technical questions (24/24/12), 8 projects (3/3/2), 3 mocks (1/1/1; 30/45/60 minutes), ordered Junior/Mid-level/Senior. 253 assessment records plus 8 projects; locales and dialect variants do not multiply counts. Difficulty and recommended seniority are distinct.

## Planned curriculum

- M00 Getting Started & Foundations: 8
- M01 Relational Model & Data Types: 8
- M02 Single-Table Queries: 10
- M03 Aggregation & Grouping: 7
- M04 Joins & Set Operations: 9
- M05 Subqueries, CTEs & Window Functions: 10
- M06 Data Definition & Integrity: 9
- M07 Data Modification & Transactions: 9
- M08 Data Modeling & Normalization: 8
- M09 Performance & Indexes: 8
- M10 Security & Application Integration: 8
- M11 Practical Projects: 8
- M12 SQL Reference: 12
- M13 Practice & Technical Interviews: 8

Total: 122 planned entries (94 lessons, 8 projects, 12 reference categories, 8 assessment chapters), not completed.

## Practical projects

- Junior: Inventory Catalog Database
- Junior: Sales & Stock Reports
- Junior: Data Cleanup & Validation
- Mid-level: Order Processing with Transactions
- Mid-level: Analytics with Window Functions
- Mid-level: Schema Migration & Refactoring
- Senior: Query Performance Tuning
- Senior: Secure Data Access Layer

All projects use the fictional inventory dataset and require instructions, expected results, validation and a rubric.
