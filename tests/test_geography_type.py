import pytest
from basecode import SnowflakeDDLParser, ParseError


def test_geography_type_parses():
    sql = """
    CREATE OR REPLACE TABLE places (
      id NUMBER,
      location GEOGRAPHY
    );
    """
    p = SnowflakeDDLParser()
    ast = p.parse(sql)
    assert ast.table_name == "places"
    assert any(c.name == "location" and c.type_name == "GEOGRAPHY" for c in ast.columns)


def test_geography_case_insensitive():
    sql = "CREATE TABLE t ( loc geography );"
    p = SnowflakeDDLParser()
    ast = p.parse(sql)
    assert any(c.name == "loc" and c.type_name == "GEOGRAPHY" for c in ast.columns)


def test_unknown_type_fails():
    sql = "CREATE TABLE t ( x MADEUPTYPE );"
    p = SnowflakeDDLParser()
    with pytest.raises(ParseError):
        p.parse(sql)
