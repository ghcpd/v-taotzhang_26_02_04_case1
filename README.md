# Snowflake DDL Parser — GEOGRAPHY Type Support

This small project contains a minimal Snowflake DDL parser (`basecode.py`) and tests for adding support for the `GEOGRAPHY` column type.

## Summary of change ✅
- Added `GEOGRAPHY` to the parser's allowed type list (`_SUPPORTED_TYPES`) in `basecode.py`.
- Matching is case-insensitive (the parser normalizes types using `.upper()`).
- No other behavior or public API changed.

This is a minimal and safe change because the parser was already performing normalization to uppercase and validating against a fixed set; adding `GEOGRAPHY` is a single-entry whitelist update and does not add new dependencies or change parsing structure.

## Files
- `basecode.py` — Parser implementation and AST.
- `tests/test_geography_type.py` — Pytest tests covering:
  - Parsing a `CREATE OR REPLACE TABLE` with `GEOGRAPHY`.
  - Case-insensitive handling: `geography`.
  - Negative test: unknown type `MADEUPTYPE` raises `ParseError`.
- `run_tests.sh` — Bash script to create a virtualenv, install `pytest`, and run tests.
- `run_tests.ps1` — PowerShell equivalent for Windows.

## Run tests (POSIX)

```sh
./run_tests.sh
```

## Run tests (Windows PowerShell)

```powershell
.\






- Normalization ensures that the canonical type stored in the AST is uppercase.- The parser intentionally uses a strict allow-list for types; this change preserves that policy and only expands it to include `GEOGRAPHY`.## Design notes```un_tests.ps1