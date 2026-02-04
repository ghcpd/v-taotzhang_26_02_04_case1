# Snowflake DDL Parser with GEOGRAPHY Type Support

## Overview

This is a minimal Snowflake DDL parser that supports a simplified subset of Snowflake SQL syntax. The parser can parse `CREATE TABLE` and `CREATE OR REPLACE TABLE` statements with column definitions and type validation.

### Key Features
- **Simplified Snowflake DDL Support**: Parses basic `CREATE TABLE` and `CREATE OR REPLACE TABLE` statements
- **Type Validation**: Strict type allow-list to catch unsupported types early
- **GEOGRAPHY Type Support**: Full support for Snowflake's spatial data type
- **Case-Insensitive Parsing**: Type names are normalized to uppercase
- **Error Handling**: Clear `ParseError` exceptions for invalid SQL or unsupported types

---

## Architecture

### Core Components

#### AST Nodes (`dataclasses`)
- **`ColumnDef`**: Represents a column definition with name and type
- **`CreateTable`**: Represents a CREATE TABLE statement with metadata and columns

#### Parser (`SnowflakeDDLParser`)
The main parser class with the following responsibilities:
- **Tokenization**: Converts SQL strings into a list of tokens
- **Parsing**: Implements recursive descent parsing for the supported grammar
- **Type Validation**: Checks column types against the supported type allow-list
- **Error Handling**: Raises `ParseError` for invalid syntax or unsupported types

### Supported Grammar

```
CREATE [OR REPLACE] TABLE <identifier> ( <column_definition> {, <column_definition>}* );

<column_definition> ::= <identifier> <type>

<type> ::= NUMBER 
         | VARCHAR 
         | TEXT 
         | BOOLEAN 
         | DATE 
         | TIMESTAMP_NTZ 
         | GEOGRAPHY
```

### Supported Types

The parser maintains a strict allow-list of supported Snowflake data types:

| Type | Description |
|------|-------------|
| `NUMBER` | Numeric values (integers and decimals) |
| `VARCHAR` | Variable-length strings |
| `TEXT` | Text data (alias for VARCHAR) |
| `BOOLEAN` | Boolean values (TRUE/FALSE) |
| `DATE` | Date values |
| `TIMESTAMP_NTZ` | Timestamp without timezone |
| `GEOGRAPHY` | Geospatial/spatial data types |

---

## Implementation Details: GEOGRAPHY Type Support

### Change Summary

**File Modified**: `basecode.py`  
**Lines Changed**: 1 line added to `_SUPPORTED_TYPES` set

```python
# Before
_SUPPORTED_TYPES = {
    "NUMBER",
    "VARCHAR",
    "TEXT",
    "BOOLEAN",
    "DATE",
    "TIMESTAMP_NTZ",
}

# After
_SUPPORTED_TYPES = {
    "NUMBER",
    "VARCHAR",
    "TEXT",
    "BOOLEAN",
    "DATE",
    "TIMESTAMP_NTZ",
    "GEOGRAPHY",
}
```

### Why This Change Is Safe and Minimal

1. **Minimal Code Change**: Only one string was added to an existing set
2. **Preserves Existing Behavior**: All existing supported types continue to work unchanged
3. **Maintains Strict Validation**: Unknown types (other than GEOGRAPHY) are still rejected
4. **Case-Insensitive**: The existing `_is_supported_type()` method already converts to uppercase, so `geography`, `GEOGRAPHY`, and `GeOgRaPhY` all work
5. **No Dependencies Added**: No new imports or external libraries required
6. **API Compatibility**: The public API and AST structure remain unchanged

### How It Works

The type validation happens in the `_parse_columns()` method:

```python
def _parse_columns(self, tokens: List[str]) -> List[ColumnDef]:
    cols: List[ColumnDef] = []
    while True:
        col_name = self._pop_identifier(tokens)
        type_name = self._pop_identifier(tokens)

        # Type validation - now includes GEOGRAPHY
        if not self._is_supported_type(type_name):
            raise ParseError(f"Unsupported type: {type_name}")

        cols.append(ColumnDef(name=col_name, type_name=type_name.upper()))
        # ...
```

When a column type is parsed:
1. The token is extracted as a string
2. `_is_supported_type()` converts it to uppercase and checks against `_SUPPORTED_TYPES`
3. If found, it's added to the AST as a normalized (uppercase) `ColumnDef`
4. If not found, a `ParseError` is raised immediately

---

## Usage Examples

### Basic CREATE TABLE with GEOGRAPHY

```python
from basecode import SnowflakeDDLParser

parser = SnowflakeDDLParser()

# Parse a CREATE TABLE statement
sql = "CREATE TABLE places (id NUMBER, location GEOGRAPHY);"
result = parser.parse(sql)

print(result.table_name)  # "places"
print(result.replace)      # False
print(result.columns)      # [ColumnDef(name='id', type_name='NUMBER'), 
                           #  ColumnDef(name='location', type_name='GEOGRAPHY')]
```

### CREATE OR REPLACE with GEOGRAPHY

```python
sql = "CREATE OR REPLACE TABLE retail_locations (store_id NUMBER, coordinates GEOGRAPHY);"
result = parser.parse(sql)

print(result.replace)  # True
print(result.columns[1].type_name)  # "GEOGRAPHY"
```

### Case-Insensitive Type Names

```python
# All of these work:
parser.parse("CREATE TABLE t (col GEOGRAPHY);")
parser.parse("CREATE TABLE t (col geography);")
parser.parse("CREATE TABLE t (col GeOgRaPhY);")

# The parsed type is always normalized:
result = parser.parse("CREATE TABLE t (col geography);")
print(result.columns[0].type_name)  # "GEOGRAPHY"
```

### Mixed Types in One Table

```python
sql = """
CREATE OR REPLACE TABLE city_info (
    city_id NUMBER,
    city_name VARCHAR,
    founded_date DATE,
    boundary_polygon GEOGRAPHY,
    is_capital BOOLEAN,
    last_updated TIMESTAMP_NTZ
);
"""
result = parser.parse(sql)
# Successfully parses all 6 columns with mixed types
```

### Error Handling

```python
# Unknown types are rejected
try:
    parser.parse("CREATE TABLE t (col UNKNOWNTYPE);")
except ParseError as e:
    print(f"Error: {e}")  # "Unsupported type: UNKNOWNTYPE"

# Similar but not exact type names are rejected
try:
    parser.parse("CREATE TABLE t (col GEOGRAPH);")
except ParseError as e:
    print(f"Error: {e}")  # "Unsupported type: GEOGRAPH"
```

---

## Testing

### Test Coverage

The test suite (`tests/test_geography_type.py`) includes:

#### Functional Tests
- ✅ Basic GEOGRAPHY type recognition
- ✅ GEOGRAPHY in CREATE OR REPLACE TABLE
- ✅ Case-insensitive type matching (GEOGRAPHY, geography, GeOgRaPhY)
- ✅ GEOGRAPHY alongside other supported types
- ✅ Tables with only GEOGRAPHY columns
- ✅ Existing supported types still work
- ✅ Unknown types are still rejected
- ✅ Similar but not exact type names are rejected
- ✅ Complex realistic schemas with GEOGRAPHY
- ✅ Multiple GEOGRAPHY columns in a single table

#### Non-Functional Tests
- Validation that unknown types fail with appropriate error messages
- Integration tests combining multiple features

### Running Tests

#### Windows (PowerShell)
```powershell
.\run_tests.ps1
```

#### Linux/macOS (Bash)
```bash
./run_tests.sh
```

#### Manual Test Run
```bash
python -m pytest tests/test_geography_type.py -v
```

---

## File Structure

```
.
├── basecode.py                      # Main parser implementation
├── README.md                        # This file
├── run_tests.sh                     # Bash test runner
├── run_tests.ps1                    # PowerShell test runner
└── tests/
    ├── __init__.py                  # Package marker
    └── test_geography_type.py       # Comprehensive test suite
```

---

## Requirements

### System Requirements
- Python 3.7+

### Dependencies
- **pytest**: For running the test suite
  - Installed automatically by the test runner scripts

---

## Development Notes

### Design Decisions

1. **Strict Type Allow-List**
   - The parser intentionally maintains a strict list of supported types
   - This catches errors early rather than deferring to runtime semantic analysis
   - New types are added explicitly only when needed

2. **Case-Insensitive Type Names**
   - Follows SQL conventions where keywords and types are case-insensitive
   - Internal representation uses uppercase for consistency
   - User input can be any case variation

3. **Simple Tokenizer**
   - The tokenizer is intentionally naive (whitespace-split)
   - Sufficient for the simplified grammar supported
   - Not intended for full Snowflake SQL parsing

4. **Frozen Dataclasses**
   - AST nodes use frozen dataclasses for immutability
   - Prevents accidental modification of parse trees

### Future Enhancements (Out of Scope)

- Support for column constraints (NOT NULL, PRIMARY KEY, etc.)
- Support for default values
- Support for column comments
- Support for table properties/options
- Full Snowflake SQL coverage (INSERT, SELECT, etc.)
- Semantic validation of GEOGRAPHY functions/operations

---

## Limitations

### Known Limitations

1. **Simplified Grammar**: Only supports the basic subset shown above
2. **No Semantic Analysis**: Does not validate whether column combinations make sense
3. **Limited Tokenizer**: Whitespace-based tokenization doesn't handle complex expressions
4. **Type-Only Validation**: Does not validate GEOGRAPHY-specific constraints or operations
5. **Case Sensitivity**: Table and column names are case-sensitive (as per implementation)

### Out of Scope

- Full Snowflake documentation support
- Support for user-defined types
- Support for structured/object types
- Support for array/map types
- Full constraint support
- Table partitioning/clustering specifications

---

## Troubleshooting

### Common Errors

#### ParseError: "Unsupported type: MADEUPTYPE"
- **Cause**: Type name is not in the supported types list
- **Solution**: Use one of the supported types (NUMBER, VARCHAR, TEXT, BOOLEAN, DATE, TIMESTAMP_NTZ, GEOGRAPHY)

#### ParseError: "Expected identifier, got ("
- **Cause**: Syntax error in SQL (e.g., missing column name)
- **Solution**: Check that the SQL follows the grammar: `CREATE [OR REPLACE] TABLE name (col1 type1, col2 type2);`

#### ParseError: "Unexpected trailing tokens"
- **Cause**: Extra tokens after the closing parenthesis
- **Solution**: Ensure only an optional semicolon follows the closing parenthesis

### Running Tests Fails

**Issue**: Import errors when running tests

**Solution**: Ensure the tests are run from the project root directory:
```bash
cd /path/to/project
./run_tests.ps1  # or ./run_tests.sh
```

---

## License

This parser is provided as-is for educational and development purposes.

---

## Version History

### v1.1.0 (Current)
- Added support for GEOGRAPHY type
- Maintains strict type validation
- Case-insensitive type matching
- Comprehensive test suite

### v1.0.0
- Initial release
- Support for NUMBER, VARCHAR, TEXT, BOOLEAN, DATE, TIMESTAMP_NTZ types
