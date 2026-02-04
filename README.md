# Snowflake DDL Parser

Small parser supporting a subset of Snowflake CREATE TABLE statements.

Usage:

- parse SQL with SnowflakeDDLParser.parse(sql)

Supported types: NUMBER, VARCHAR, TEXT, BOOLEAN, DATE, TIMESTAMP_NTZ, GEOGRAPHY

Testing:

- pytest
