# Snowflake DDL Parser

A minimal Python library for parsing a subset of Snowflake DDL (Data Definition Language) statements. This parser supports basic `CREATE [OR REPLACE] TABLE` statements with a limited set of column types.

## Features

- Parses `CREATE [OR REPLACE] TABLE` statements
- Supports a curated list of Snowflake data types
- Case-insensitive type recognition
- Strict validation: only allowed types are accepted
- Simple AST (Abstract Syntax Tree) output

## Supported Data Types

The parser recognizes the following Snowflake data types:

- `NUMBER`
- `VARCHAR`
- `TEXT`
- `BOOLEAN`
- `DATE`
- `TIMESTAMP_NTZ`
- `GEOGRAPHY` (added for spatial data support)

All types are case-insensitive (e.g., `geography`, `GEOGRAPHY`, `Geography`).

## Usage

### Installation

Clone the repository and ensure Python 3.6+ is installed.

```bash
git clone <repository-url>
cd snowflake-ddl-parser
```

### Basic Usage

```python
from basecode import SnowflakeDDLParser

parser = SnowflakeDDLParser()

sql = """
CREATE OR REPLACE TABLE places (
  id NUMBER,
  location GEOGRAPHY
);
"""

try:
    ast = parser.parse(sql)
    print(f"Table: {ast.table_name}")
    print(f"Replace: {ast.replace}")
    for col in ast.columns:
        print(f"Column: {col.name} {col.type_name}")
except ParseError as e:
    print(f"Parse error: {e}")
```

### AST Structure

The parser returns a `CreateTable` object with:

- `replace`: Boolean indicating if `OR REPLACE` was used
- `table_name`: String name of the table
- `columns`: List of `ColumnDef` objects, each with `name` and `type_name`

## Limitations

- Only supports `CREATE [OR REPLACE] TABLE` syntax
- Limited to the supported data types listed above
- No support for constraints, indexes, or other DDL features
- Basic tokenization (may not handle complex SQL syntax)

## Development

### Running Tests

Use the provided scripts to run tests:

**Linux/Mac:**
```bash
./run_tests.sh
```

**Windows:**
```powershell
.\run_tests.ps1
```

### Adding New Types

To add support for additional data types:

1. Add the type name (uppercase) to `_SUPPORTED_TYPES` in `SnowflakeDDLParser`
2. Update the README with the new type
3. Add tests in `tests/test_geography_type.py` or a new test file

## Contributing

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Ensure all tests pass
5. Submit a pull request

## License

This project is licensed under the MIT License.