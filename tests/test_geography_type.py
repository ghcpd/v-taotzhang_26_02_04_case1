import os
import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from basecode import SnowflakeDDLParser, ParseError, ColumnDef, CreateTable


def test_parse_create_table_with_geography():
    sql = """
    CREATE OR REPLACE TABLE places (
      id NUMBER,
      location GEOGRAPHY
    );
    """
    parser = SnowflakeDDLParser()
    tbl = parser.parse(sql)

    assert isinstance(tbl, CreateTable)
    assert tbl.replace is True
    assert tbl.table_name == "places"
    assert tbl.columns == [
        ColumnDef(name="id", type_name="NUMBER"),
        ColumnDef(name="location", type_name="GEOGRAPHY"),
    ]


def test_geography_case_insensitive():
    sql = "CREATE TABLE places (location geography);"
    parser = SnowflakeDDLParser()
    tbl = parser.parse(sql)
    assert tbl.columns[0].type_name == "GEOGRAPHY"


def test_unknown_type_raises():
    sql = "CREATE TABLE places (location MADEUPTYPE);"
    parser = SnowflakeDDLParser()
    try:
        parser.parse(sql)
        assert False, "Expected ParseError for unknown type"
    except ParseError as e:
        assert "Unsupported type" in str(e)
