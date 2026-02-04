# Snowflake DDL Parser — GEOGRAPHY Support

This tiny parser recognizes a small subset of Snowflake CREATE TABLE DDL. This change adds support for the `GEOGRAPHY` type.

What changed
- `GEOGRAPHY` added to the strict allow-list of supported types.
- Matching is case-insensitive; stored in AST as upper-case `GEOGRAPHY`.

Why this is minimal and safe
- Change is a single-line addition to the in-memory allow-list.
- No public API changes; AST shapes are unchanged.
- Unknown types continue to raise `ParseError`.

Running tests
- Install pytest: `pip install pytest`
- Run: `pytest -q`
