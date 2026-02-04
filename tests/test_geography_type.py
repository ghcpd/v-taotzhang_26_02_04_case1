import pytest

from basecode import SnowflakeDDLParser, ParseError, ColumnDef


def test_parse_geography_type_success():
    sql = """
    CREATE OR REPLACE TABLE places (
      id NUMBER,
      location GEOGRAPHY
    );
    """
    parser = SnowflakeDDLParser()
    ct = parser.parse(sql)

    assert ct.replace is True
    assert ct.table_name == "places"

    # types are normalized to upper-case in the AST
    assert any(c.name == "location" and c.type_name == "GEOGRAPHY" for c in ct.columns)


@pytest.mark.parametrize("type_repr", ["GEOGRAPHY", "geography", "GeOgRaPhY"])
def test_geography_case_insensitive(type_repr):
    sql = f"CREATE TABLE t (location {type_repr});"
    parser = SnowflakeDDLParser()
    ct = parser.parse(sql)
    assert ct.columns[0].type_name == "GEOGRAPHY"


def test_unknown_type_raises():
    sql = "CREATE TABLE t (location MADEUPTYPE);"
    parser = SnowflakeDDLParser()
    with pytest.raises(ParseError):
        parser.parse(sql)
