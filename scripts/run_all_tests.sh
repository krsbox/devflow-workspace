#!/bin/bash
# Run All Tests Across Workspace
# Executes tests for all packages and generates combined coverage report

set -e

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
RED='\033[0;31m'
NC='\033[0m'

WORKSPACE_ROOT="/media/sunil-kr/storage/workspace"
REPORT_DIR="$WORKSPACE_ROOT/test-reports"

echo -e "${BLUE}╔═══════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║                                                           ║${NC}"
echo -e "${BLUE}║   DevFlow Workspace - Test Suite                         ║${NC}"
echo -e "${BLUE}║                                                           ║${NC}"
echo -e "${BLUE}╚═══════════════════════════════════════════════════════════╝${NC}"
echo ""

# Create report directory
mkdir -p "$REPORT_DIR"

# Track results
TOTAL_TESTS=0
PASSED_TESTS=0
FAILED_PACKAGES=()

# Function to run tests for a package
run_package_tests() {
    local package_path=$1
    local package_name=$2
    
    echo -e "${BLUE}Testing: ${package_name}${NC}"
    echo "─────────────────────────────────────────────────────────"
    
    if [ ! -d "$package_path/tests" ]; then
        echo -e "${YELLOW}⚠️  No tests directory found${NC}"
        echo ""
        return 0
    fi
    
    cd "$package_path"
    
    if pytest tests/ -v --cov=src --cov-report=term --cov-report=html:"$REPORT_DIR/$package_name" 2>&1 | tee "$REPORT_DIR/$package_name.log"; then
        echo -e "${GREEN}✅ $package_name tests passed${NC}"
        ((PASSED_TESTS++))
    else
        echo -e "${RED}❌ $package_name tests failed${NC}"
        FAILED_PACKAGES+=("$package_name")
    fi
    
    echo ""
    cd "$WORKSPACE_ROOT"
}

# Test devflow-intelligence
if [ -d "$WORKSPACE_ROOT/packages/devflow-intelligence" ]; then
    run_package_tests "$WORKSPACE_ROOT/packages/devflow-intelligence" "devflow-intelligence"
    ((TOTAL_TESTS++))
fi

# Test code-review-toolkit
if [ -d "$WORKSPACE_ROOT/tools/code-review-toolkit" ]; then
    run_package_tests "$WORKSPACE_ROOT/tools/code-review-toolkit" "code-review-toolkit"
    ((TOTAL_TESTS++))
fi

# Test devflow-tracker (if it has tests)
if [ -d "$WORKSPACE_ROOT/packages/devflow-tracker/tests" ]; then
    run_package_tests "$WORKSPACE_ROOT/packages/devflow-tracker" "devflow-tracker"
    ((TOTAL_TESTS++))
fi

# Summary
echo -e "${BLUE}╔═══════════════════════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║                                                           ║${NC}"
echo -e "${BLUE}║   Test Summary                                            ║${NC}"
echo -e "${BLUE}║                                                           ║${NC}"
echo -e "${BLUE}╚═══════════════════════════════════════════════════════════╝${NC}"
echo ""
echo "Total packages tested: $TOTAL_TESTS"
echo "Passed: $PASSED_TESTS"
echo "Failed: ${#FAILED_PACKAGES[@]}"
echo ""

if [ ${#FAILED_PACKAGES[@]} -gt 0 ]; then
    echo -e "${RED}Failed packages:${NC}"
    for pkg in "${FAILED_PACKAGES[@]}"; do
        echo "  - $pkg"
    done
    echo ""
    echo -e "${YELLOW}Check logs in: $REPORT_DIR${NC}"
    exit 1
else
    echo -e "${GREEN}✅ All tests passed!${NC}"
    echo ""
    echo "Coverage reports:"
    for report in "$REPORT_DIR"/*/index.html; do
        if [ -f "$report" ]; then
            echo "  - file://$report"
        fi
    done
fi
