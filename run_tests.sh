#!/bin/bash
#
# Test runner script for Snowflake DDL Parser with GEOGRAPHY support
# Runs the test suite using pytest
#
# Usage: ./run_tests.sh
#

set -e  # Exit on error

# Color output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${YELLOW}========================================${NC}"
echo -e "${YELLOW}Snowflake DDL Parser - Test Runner${NC}"
echo -e "${YELLOW}========================================${NC}"
echo ""

# Get the directory where this script is located
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$SCRIPT_DIR"

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo -e "${RED}Error: Python 3 is not installed or not in PATH${NC}"
    exit 1
fi

echo "Python version:"
python3 --version
echo ""

# Check if pytest is installed, install if needed
echo -e "${YELLOW}Checking dependencies...${NC}"
if ! python3 -m pip show pytest > /dev/null 2>&1; then
    echo "pytest not found. Installing..."
    python3 -m pip install pytest --quiet
    if [ $? -eq 0 ]; then
        echo -e "${GREEN}✓ pytest installed successfully${NC}"
    else
        echo -e "${RED}✗ Failed to install pytest${NC}"
        exit 1
    fi
else
    echo -e "${GREEN}✓ pytest is already installed${NC}"
fi
echo ""

# Run the tests
echo -e "${YELLOW}Running tests...${NC}"
echo ""

if python3 -m pytest tests/test_geography_type.py -v --tb=short; then
    echo ""
    echo -e "${GREEN}========================================${NC}"
    echo -e "${GREEN}All tests passed! ✓${NC}"
    echo -e "${GREEN}========================================${NC}"
    exit 0
else
    echo ""
    echo -e "${RED}========================================${NC}"
    echo -e "${RED}Some tests failed! ✗${NC}"
    echo -e "${RED}========================================${NC}"
    exit 1
fi
