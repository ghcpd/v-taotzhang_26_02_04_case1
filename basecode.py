from __future__ import annotations

from dataclasses import dataclass
from typing import List, Optional


class ParseError(ValueError):
    pass


# ----------------------------
# AST Nodes
# ----------------------------
@dataclass(frozen=True)
class ColumnDef:
    name: str
    type_name: str


@dataclass(frozen=True)
class CreateTable:
    replace: bool
    table_name: str
    columns: List[ColumnDef]


# ----------------------------
# Parser (minimal / simplified)
# ----------------------------
class SnowflakeDDLParser:
    """
    Extremely small Snowflake DDL parser that supports:

        CREATE [OR REPLACE] TABLE <name> ( <colname> <type>, ... );

    Type parsing is intentionally limited to a fixed allow-list.
    """

    # Intentionally incomplete list (for evaluation purposes)
    _SUPPORTED_TYPES = {
        "NUMBER",
        "VARCHAR",
        "TEXT",
        "BOOLEAN",
        "DATE",
        "TIMESTAMP_NTZ",
        # Added to support Snowflake GEOGRAPHY type (case-insensitive)
        "GEOGRAPHY",
    }

    def parse(self, sql: str) -> CreateTable:
        tokens = self._tokenize(sql)
        self._expect(tokens, "CREATE")
        replace = False

        # Optional "OR REPLACE"
        if self._peek(tokens) == "OR":
            self._pop(tokens)  # OR
            self._expect(tokens, "REPLACE")
            replace = True

        self._expect(tokens, "TABLE")
        table_name = self._pop_identifier(tokens)

        self._expect(tokens, "(")
        columns = self._parse_columns(tokens)
        self._expect(tokens, ")")

        # Optional trailing semicolon
        if self._peek(tokens) == ";":
            self._pop(tokens)

        # Must be fully consumed
        if tokens:
            raise ParseError(f"Unexpected trailing tokens: {tokens}")

        return CreateTable(replace=replace, table_name=table_name, columns=columns)

    def _parse_columns(self, tokens: List[str]) -> List[ColumnDef]:
        cols: List[ColumnDef] = []
        while True:
            col_name = self._pop_identifier(tokens)
            type_name = self._pop_identifier(tokens)

            # Type validation (currently fails for GEOGRAPHY)
            if not self._is_supported_type(type_name):
                raise ParseError(f"Unsupported type: {type_name}")

            cols.append(ColumnDef(name=col_name, type_name=type_name.upper()))

            if self._peek(tokens) == ",":
                self._pop(tokens)
                continue
            break
        return cols

    def _is_supported_type(self, type_name: str) -> bool:
        # The library chooses to be strict: only allow types in the list.
        return type_name.upper() in self._SUPPORTED_TYPES

    # ----------------------------
    # Tokenization / Helpers
    # ----------------------------
    def _tokenize(self, sql: str) -> List[str]:
        """
        VERY naive tokenizer:
        - splits on whitespace
        - isolates parentheses, commas, semicolons
        - keeps identifiers as-is
        """
        s = sql.strip()
        for ch in ("(", ")", ",", ";"):
            s = s.replace(ch, f" {ch} ")
        # Normalize multi-space and split
        raw = [t for t in s.split() if t]
        return raw

    def _expect(self, tokens: List[str], expected: str) -> None:
        tok = self._pop(tokens)
        if tok is None or tok.upper() != expected:
            raise ParseError(f"Expected {expected}, got {tok}")

    def _pop(self, tokens: List[str]) -> Optional[str]:
        return tokens.pop(0) if tokens else None

    def _peek(self, tokens: List[str]) -> Optional[str]:
        return tokens[0].upper() if tokens else None

    def _pop_identifier(self, tokens: List[str]) -> str:
        tok = self._pop(tokens)
        if tok is None:
            raise ParseError("Unexpected end of input while reading identifier")
        # Minimal identifier check: disallow punctuation tokens
        if tok in ("(", ")", ",", ";"):
            raise ParseError(f"Expected identifier, got {tok}")
        return tok
