# Snowflake DDL Parser — GEOGRAPHY Type Support 🔧

This repository contains a tiny Snowflake DDL parser and a small test suite. The parser supports a minimal subset of CREATE TABLE syntax and performs strict type validation.

## Change Summary ✅
- Added support for the Snowflake `GEOGRAPHY` type in `SnowflakeDDLParser._SUPPORTED_TYPES`.
- The change is case-insensitive and keeps the parser's strict type validation for all other types.
- Added tests and convenience scripts to reproduce and validate the fix.

## Why this change is minimal & safe 💡
- The modification is a single-line update to the existing allow-list; no behavior or public API was changed.
- The parser continues to normalize types to upper-case in the AST and continues to raise `ParseError` for unknown types.

## Files added
- `tests/test_geography_type.py` — unit tests for GEOGRAPHY support and case insensitivity, plus a negative test for unknown types.
- `run_tests.sh` — Unix/macOS helper script to create venv, install `pytest`, and run tests.
- `run_tests.ps1` — Windows PowerShell equivalent of `run_tests.sh`.

## Running tests
Unix/macOS:

    ./run_tests.sh

Windows (PowerShell):

    .\run_tests.ps1

Or run with an existing Python environment:

    python -m pip install -U pytest
    python -m pytest -q

## Notes
- This repository intentionally keeps the parser small and focused on the capabilities required for the exercise.
- No extra dependencies were introduced.
