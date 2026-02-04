import pytest
from basecode import SnowflakeDDLParser, ParseError

parser = SnowflakeDDLParser()

def test_geography_type():
    sql = """
    CREATE OR REPLACE TABLE places (
      id NUMBER,
      location GEOGRAPHY
    );
    """
    ast = parser.parse(sql)
    assert any(c.type_name == 'GEOGRAPHY' for c in ast.columns)


def test_geography_case_insensitive():
    sql = "CREATE TABLE t (location geography);"
    ast = parser.parse(sql)
    assert ast.columns[0].type_name == 'GEOGRAPHY'


def test_unknown_type_fails():
    sql = "CREATE TABLE t (location MADEUPTYPE);"
    with pytest.raises(ParseError):
        parser.parse(sql)
