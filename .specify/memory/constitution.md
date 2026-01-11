<!--
Sync Impact Report:
- Version change: N/A (initial version) → 1.1.0
- Added principles: Data Persistence, Database Operations with SQLAlchemy, Error Handling
- Templates requiring updates: ✅ No updates needed
- Follow-up TODOs: None
-->
# Todo CLI Constitution

## Core Principles

### I. CLI Interface
Every library exposes functionality via CLI; Text in/out protocol: stdin/args → stdout, errors → stderr; Support JSON + human-readable formats

### II. Test-First (NON-NEGOTIABLE)
TDD mandatory: Tests written → User approved → Tests fail → Then implement; Red-Green-Refactor cycle strictly enforced

### III. Integration Testing
Focus areas requiring integration tests: New library contract tests, Contract changes, Inter-service communication, Shared schemas

### IV. Data Persistence
All data must persist between sessions; Use file-based or database storage to ensure user data is maintained across application restarts

### V. Database Operations with SQLAlchemy
Use SQLAlchemy ORM for database operations; Follow database normalization principles; Write migration scripts for schema changes

### VI. Error Handling
Implement proper error handling for database operations; All error conditions must be caught and handled gracefully with appropriate user feedback

## Additional Constraints

Technology stack requirements include:
- Python 3.13 or higher
- Typer for CLI framework
- SQLAlchemy for database operations when persistence is required
- Support for JSON and human-readable formats

## Development Workflow

All code changes must:
- Follow the red-green-refactor cycle
- Include appropriate unit and integration tests
- Pass all existing tests before merging
- Follow Python best practices and PEP 8 style guidelines

## Governance

This constitution supersedes all other practices; Amendments require documentation, approval, and migration plan when applicable.

All PRs/reviews must verify compliance; Complexity must be justified; Use development guidelines for runtime development guidance.

**Version**: 1.1.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-01
