import pytest
from basecode import SnowflakeDDLParser, ParseError


class TestGeographyType:
    def setup_method(self):
        self.parser = SnowflakeDDLParser()

    def test_geography_type_uppercase(self):
        sql = """
        CREATE OR REPLACE TABLE places (
          id NUMBER,
          location GEOGRAPHY
        );
        """
        ast = self.parser.parse(sql)
        assert ast.table_name == "places"
        assert ast.replace is True
        assert len(ast.columns) == 2
        assert ast.columns[0].name == "id"
        assert ast.columns[0].type_name == "NUMBER"
        assert ast.columns[1].name == "location"
        assert ast.columns[1].type_name == "GEOGRAPHY"

    def test_geography_type_lowercase(self):
        sql = """
        CREATE TABLE test_table (
          col1 geography
        );
        """
        ast = self.parser.parse(sql)
        assert ast.table_name == "test_table"
        assert ast.replace is False
        assert len(ast.columns) == 1
        assert ast.columns[0].name == "col1"
        assert ast.columns[0].type_name == "GEOGRAPHY"

    def test_geography_type_mixed_case(self):
        sql = """
        CREATE OR REPLACE TABLE mixed (
          data GeOgRaPhY
        );
        """
        ast = self.parser.parse(sql)
        assert ast.table_name == "mixed"
        assert ast.replace is True
        assert len(ast.columns) == 1
        assert ast.columns[0].name == "data"
        assert ast.columns[0].type_name == "GEOGRAPHY"

    def test_unknown_type_still_fails(self):
        sql = """
        CREATE TABLE fail_test (
          bad_col MADEUPTYPE
        );
        """
        with pytest.raises(ParseError, match="Unsupported type: MADEUPTYPE"):
            self.parser.parse(sql)

    def test_existing_types_still_work(self):
        sql = """
        CREATE OR REPLACE TABLE existing (
          num NUMBER,
          txt VARCHAR,
          bool BOOLEAN,
          dt DATE,
          ts TIMESTAMP_NTZ
        );
        """
        ast = self.parser.parse(sql)
        assert ast.table_name == "existing"
        assert ast.replace is True
        assert len(ast.columns) == 5
        expected_types = ["NUMBER", "VARCHAR", "BOOLEAN", "DATE", "TIMESTAMP_NTZ"]
        for i, col in enumerate(ast.columns):
            assert col.type_name == expected_types[i]