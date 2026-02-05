#!/bin/bash

echo "=========================================="
echo "User Management Application - Setup Verification"
echo "=========================================="
echo ""

# Color codes
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check Java
echo -n "Checking Java... "
if command -v java &> /dev/null; then
    JAVA_VERSION=$(java -version 2>&1 | awk -F '"' '/version/ {print $2}' | cut -d'.' -f1)
    if [ "$JAVA_VERSION" -ge 17 ]; then
        echo -e "${GREEN}✓ Java $JAVA_VERSION found${NC}"
    else
        echo -e "${RED}✗ Java 17+ required, found Java $JAVA_VERSION${NC}"
    fi
else
    echo -e "${RED}✗ Java not found${NC}"
fi

# Check Maven
echo -n "Checking Maven... "
if command -v mvn &> /dev/null; then
    MVN_VERSION=$(mvn -version | grep "Apache Maven" | awk '{print $3}')
    echo -e "${GREEN}✓ Maven $MVN_VERSION found${NC}"
else
    echo -e "${RED}✗ Maven not found${NC}"
fi

# Check MySQL
echo -n "Checking MySQL... "
if command -v mysql &> /dev/null; then
    MYSQL_VERSION=$(mysql --version | awk '{print $5}' | cut -d',' -f1)
    echo -e "${GREEN}✓ MySQL $MYSQL_VERSION found${NC}"
else
    echo -e "${RED}✗ MySQL not found${NC}"
fi

echo ""
echo "=========================================="
echo "Project Structure Verification"
echo "=========================================="
echo ""

# Check project files
check_file() {
    if [ -f "$1" ]; then
        echo -e "${GREEN}✓${NC} $1"
    else
        echo -e "${RED}✗${NC} $1"
    fi
}

check_dir() {
    if [ -d "$1" ]; then
        FILE_COUNT=$(find "$1" -type f | wc -l | xargs)
        echo -e "${GREEN}✓${NC} $1 (${FILE_COUNT} files)"
    else
        echo -e "${RED}✗${NC} $1"
    fi
}

echo "Configuration Files:"
check_file "pom.xml"
check_file "src/main/resources/application.properties"
check_file "README.md"
check_file "QUICKSTART.md"
check_file "database-setup.sql"

echo ""
echo "Backend Source:"
check_file "src/main/java/com/usermgmt/UserManagementApplication.java"
check_dir "src/main/java/com/usermgmt/controller"
check_dir "src/main/java/com/usermgmt/service"
check_dir "src/main/java/com/usermgmt/repository"
check_dir "src/main/java/com/usermgmt/entity"
check_dir "src/main/java/com/usermgmt/dto"
check_dir "src/main/java/com/usermgmt/security"
check_dir "src/main/java/com/usermgmt/config"
check_dir "src/main/java/com/usermgmt/exception"

echo ""
echo "Frontend Files:"
check_file "src/main/resources/static/index.html"
check_file "src/main/resources/static/signup.html"
check_file "src/main/resources/static/dashboard.html"
check_file "src/main/resources/static/profile.html"
check_file "src/main/resources/static/css/style.css"
check_file "src/main/resources/static/js/utils.js"
check_file "src/main/resources/static/js/auth.js"
check_file "src/main/resources/static/js/profile.js"

echo ""
echo "Test Files:"
check_dir "src/test/java/com/usermgmt"

echo ""
echo "=========================================="
echo "File Statistics"
echo "=========================================="
echo ""

JAVA_FILES=$(find src/main/java -name "*.java" | wc -l | xargs)
TEST_FILES=$(find src/test/java -name "*.java" | wc -l | xargs)
HTML_FILES=$(find src/main/resources/static -name "*.html" | wc -l | xargs)
JS_FILES=$(find src/main/resources/static -name "*.js" | wc -l | xargs)
CSS_FILES=$(find src/main/resources/static -name "*.css" | wc -l | xargs)

echo "Backend Java Files: $JAVA_FILES"
echo "Test Files: $TEST_FILES"
echo "HTML Files: $HTML_FILES"
echo "JavaScript Files: $JS_FILES"
echo "CSS Files: $CSS_FILES"

echo ""
echo "=========================================="
echo "Ready to Build?"
echo "=========================================="
echo ""
echo -e "${YELLOW}Next steps:${NC}"
echo "1. Update MySQL credentials in application.properties"
echo "2. Run: mysql -u root -p < database-setup.sql"
echo "3. Run: mvn clean package"
echo "4. Run: mvn spring-boot:run"
echo "5. Open: http://localhost:8080"
echo ""
echo "For detailed instructions, see QUICKSTART.md"
echo ""
