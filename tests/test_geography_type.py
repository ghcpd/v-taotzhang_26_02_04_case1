"""
Test suite for GEOGRAPHY type support in Snowflake DDL parser.

This module verifies that the parser correctly handles the GEOGRAPHY type
in CREATE TABLE and CREATE OR REPLACE TABLE statements.
"""

import sys
from pathlib import Path

# Add the parent directory to the path to import basecode
sys.path.insert(0, str(Path(__file__).parent.parent))

import pytest
from basecode import SnowflakeDDLParser, ParseError, CreateTable, ColumnDef


class TestGeographyTypeSupport:
    """Test GEOGRAPHY type recognition in various contexts."""

    def setup_method(self):
        """Initialize parser for each test."""
        self.parser = SnowflakeDDLParser()

    def test_geography_type_basic(self):
        """Test that GEOGRAPHY type is recognized in a basic CREATE TABLE statement."""
        sql = "CREATE TABLE places (id NUMBER, location GEOGRAPHY);"
        result = self.parser.parse(sql)
        
        assert isinstance(result, CreateTable)
        assert result.table_name == "places"
        assert len(result.columns) == 2
        assert result.columns[0].name == "id"
        assert result.columns[0].type_name == "NUMBER"
        assert result.columns[1].name == "location"
        assert result.columns[1].type_name == "GEOGRAPHY"
        assert result.replace is False

    def test_geography_type_with_or_replace(self):
        """Test GEOGRAPHY type in CREATE OR REPLACE TABLE (the primary use case)."""
        sql = "CREATE OR REPLACE TABLE places (id NUMBER, location GEOGRAPHY);"
        result = self.parser.parse(sql)
        
        assert isinstance(result, CreateTable)
        assert result.table_name == "places"
        assert result.replace is True
        assert len(result.columns) == 2
        assert result.columns[1].type_name == "GEOGRAPHY"

    def test_geography_type_case_insensitive_uppercase(self):
        """Test case-insensitivity: GEOGRAPHY (uppercase)."""
        sql = "CREATE TABLE locations (geo GEOGRAPHY);"
        result = self.parser.parse(sql)
        
        assert result.columns[0].type_name == "GEOGRAPHY"

    def test_geography_type_case_insensitive_lowercase(self):
        """Test case-insensitivity: geography (lowercase)."""
        sql = "CREATE TABLE locations (geo geography);"
        result = self.parser.parse(sql)
        
        assert result.columns[0].type_name == "GEOGRAPHY"

    def test_geography_type_case_insensitive_mixed(self):
        """Test case-insensitivity: GeOgRaPhY (mixed case)."""
        sql = "CREATE TABLE locations (geo GeOgRaPhY);"
        result = self.parser.parse(sql)
        
        assert result.columns[0].type_name == "GEOGRAPHY"

    def test_geography_multiple_columns(self):
        """Test GEOGRAPHY alongside other supported types."""
        sql = """
        CREATE TABLE retail_locations (
            store_id NUMBER,
            store_name VARCHAR,
            opening_date DATE,
            coordinates GEOGRAPHY,
            active BOOLEAN
        );
        """
        result = self.parser.parse(sql)
        
        assert len(result.columns) == 5
        assert result.columns[0].type_name == "NUMBER"
        assert result.columns[1].type_name == "VARCHAR"
        assert result.columns[2].type_name == "DATE"
        assert result.columns[3].type_name == "GEOGRAPHY"
        assert result.columns[4].type_name == "BOOLEAN"

    def test_geography_only_column(self):
        """Test a table with only a GEOGRAPHY column."""
        sql = "CREATE TABLE geo_data (location GEOGRAPHY);"
        result = self.parser.parse(sql)
        
        assert len(result.columns) == 1
        assert result.columns[0].name == "location"
        assert result.columns[0].type_name == "GEOGRAPHY"

    def test_existing_types_still_work(self):
        """Verify that existing supported types are not broken by GEOGRAPHY addition."""
        supported_types = [
            ("NUMBER", "CREATE TABLE t (col NUMBER);"),
            ("VARCHAR", "CREATE TABLE t (col VARCHAR);"),
            ("TEXT", "CREATE TABLE t (col TEXT);"),
            ("BOOLEAN", "CREATE TABLE t (col BOOLEAN);"),
            ("DATE", "CREATE TABLE t (col DATE);"),
            ("TIMESTAMP_NTZ", "CREATE TABLE t (col TIMESTAMP_NTZ);"),
        ]
        
        for type_name, sql in supported_types:
            result = self.parser.parse(sql)
            assert result.columns[0].type_name == type_name, f"{type_name} should still be supported"

    def test_unsupported_type_still_fails(self):
        """Verify that unknown types are still rejected (strict validation)."""
        sql = "CREATE TABLE places (id NUMBER, location MADEUPTYPE);"
        
        with pytest.raises(ParseError) as excinfo:
            self.parser.parse(sql)
        assert "Unsupported type" in str(excinfo.value)

    def test_unsupported_type_with_similar_name(self):
        """Verify that types similar to GEOGRAPHY but not exact are rejected."""
        sql = "CREATE TABLE places (id NUMBER, location GEOGRAPH);"
        
        with pytest.raises(ParseError) as excinfo:
            self.parser.parse(sql)
        assert "Unsupported type" in str(excinfo.value)

    def test_unknown_type_after_geography(self):
        """Test that unknown types still fail even when GEOGRAPHY is in the schema."""
        sql = "CREATE TABLE places (location GEOGRAPHY, unknown UNKNOWNTYPE);"
        
        with pytest.raises(ParseError) as excinfo:
            self.parser.parse(sql)
        assert "Unsupported type" in str(excinfo.value)


class TestParserIntegration:
    """Integration tests combining multiple features."""

    def setup_method(self):
        """Initialize parser for each test."""
        self.parser = SnowflakeDDLParser()

    def test_complex_schema_with_geography(self):
        """Test a realistic schema using GEOGRAPHY."""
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
        result = self.parser.parse(sql)
        
        assert result.replace is True
        assert result.table_name == "city_info"
        assert len(result.columns) == 6
        assert result.columns[3].type_name == "GEOGRAPHY"

    def test_multiple_geography_columns(self):
        """Test multiple GEOGRAPHY columns in a single table."""
        sql = """
        CREATE TABLE routes (
            route_id NUMBER,
            start_point GEOGRAPHY,
            end_point GEOGRAPHY,
            path_geometry GEOGRAPHY
        );
        """
        result = self.parser.parse(sql)
        
        geo_columns = [col for col in result.columns if col.type_name == "GEOGRAPHY"]
        assert len(geo_columns) == 3


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
