#!/bin/bash

# Frontend Verification Script
# This script verifies that all frontend files are created correctly

echo "=================================="
echo "Frontend Implementation Verification"
echo "=================================="
echo ""

# Colors
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Counter
PASSED=0
FAILED=0

# Function to check if file exists
check_file() {
    if [ -f "$1" ]; then
        echo -e "${GREEN}✓${NC} $1"
        ((PASSED++))
    else
        echo -e "${RED}✗${NC} $1 (MISSING)"
        ((FAILED++))
    fi
}

echo "Checking Frontend Files..."
echo "------------------------"

# HTML Files
check_file "src/main/resources/static/index.html"
check_file "src/main/resources/static/signup.html"
check_file "src/main/resources/static/dashboard.html"
check_file "src/main/resources/static/profile.html"

echo ""
echo "Checking CSS Files..."
echo "------------------------"

# CSS Files
check_file "src/main/resources/static/css/styles.css"
check_file "src/main/resources/static/css/auth.css"
check_file "src/main/resources/static/css/dashboard.css"
check_file "src/main/resources/static/css/profile.css"

echo ""
echo "Checking JavaScript Files..."
echo "------------------------"

# JS Files
check_file "src/main/resources/static/js/config.js"
check_file "src/main/resources/static/js/auth-utils.js"
check_file "src/main/resources/static/js/api-client.js"
check_file "src/main/resources/static/js/validators.js"
check_file "src/main/resources/static/js/ui-helpers.js"
check_file "src/main/resources/static/js/login.js"
check_file "src/main/resources/static/js/signup.js"
check_file "src/main/resources/static/js/dashboard.js"
check_file "src/main/resources/static/js/profile.js"

echo ""
echo "Checking Test Files..."
echo "------------------------"

# Test Helpers
check_file "tests/helpers/auth-helper.js"
check_file "tests/helpers/api-helper.js"
check_file "tests/helpers/form-helper.js"
check_file "tests/helpers/test-data.js"

# Test Specs
check_file "tests/e2e/auth/login.spec.js"
check_file "tests/e2e/auth/signup.spec.js"
check_file "tests/e2e/auth/logout.spec.js"
check_file "tests/e2e/user/profile-view.spec.js"
check_file "tests/e2e/user/profile-update.spec.js"
check_file "tests/e2e/user/account-delete.spec.js"
check_file "tests/e2e/navigation/navigation.spec.js"
check_file "tests/e2e/navigation/redirects.spec.js"
check_file "tests/e2e/validation/error-handling.spec.js"
check_file "tests/e2e/ui/responsive.spec.js"

echo ""
echo "Checking Configuration Files..."
echo "------------------------"

check_file "package.json"
check_file "playwright.config.js"
check_file ".gitignore"
check_file "TESTING_GUIDE.md"
check_file "FRONTEND_IMPLEMENTATION_SUMMARY.md"

echo ""
echo "=================================="
echo "Summary"
echo "=================================="
echo -e "${GREEN}Passed:${NC} $PASSED"
if [ $FAILED -gt 0 ]; then
    echo -e "${RED}Failed:${NC} $FAILED"
else
    echo -e "${GREEN}Failed:${NC} 0"
fi
echo ""

if [ $FAILED -eq 0 ]; then
    echo -e "${GREEN}✓ All files verified successfully!${NC}"
    echo ""
    echo "Next steps:"
    echo "1. Start the backend: mvn spring-boot:run"
    echo "2. Open browser to: http://localhost:8080"
    echo "3. Run tests: npm test"
    echo ""
    echo "For detailed testing instructions, see TESTING_GUIDE.md"
    exit 0
else
    echo -e "${RED}✗ Some files are missing. Please check the output above.${NC}"
    exit 1
fi
