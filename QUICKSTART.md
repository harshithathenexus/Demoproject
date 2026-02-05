# Quick Start Guide

Get the User Management application running in 5 minutes!

## Prerequisites Check

```bash
# Check Java version (need 17+)
java -version

# Check Maven version
mvn -version

# Check MySQL is running
mysql --version
```

## Step 1: Database Setup

```bash
# Login to MySQL
mysql -u root -p

# Run the setup script
mysql -u root -p < database-setup.sql

# Or manually:
CREATE DATABASE user_management_db;
```

## Step 2: Configure Application

Edit `src/main/resources/application.properties`:

```properties
# Update these lines with your MySQL credentials
spring.datasource.username=root
spring.datasource.password=YOUR_PASSWORD
```

## Step 3: Build and Run

```bash
# Navigate to project directory
cd /Users/mac/task1

# Build the project (downloads dependencies, compiles code)
mvn clean package

# Run the application
mvn spring-boot:run
```

Wait for the message: `Started UserManagementApplication`

## Step 4: Access the Application

Open your browser and go to:
```
http://localhost:8080
```

## Step 5: Create Your First Account

1. Click "Sign up" on the login page
2. Fill in the registration form:
   - Username: `testuser`
   - Email: `test@example.com`
   - Password: `Test123!@#` (must include uppercase, lowercase, digit, special char)
   - First Name: `Test`
   - Last Name: `User`
3. Click "Create Account"
4. You'll be automatically logged in and redirected to the dashboard!

## Common Issues

### Port 8080 already in use
```bash
# Find process using port 8080
lsof -i :8080

# Kill the process
kill -9 <PID>
```

### Cannot connect to MySQL
```bash
# Start MySQL service (macOS)
brew services start mysql

# Or on Linux
sudo systemctl start mysql
```

### Build fails with "package does not exist"
```bash
# Clean and rebuild
mvn clean install -U
```

## Testing the API

### Using curl

```bash
# Signup
curl -X POST http://localhost:8080/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"username":"apitest","email":"api@test.com","password":"Test123!@#","firstName":"API","lastName":"Test"}'

# Login (copy the token from response)
curl -X POST http://localhost:8080/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"username":"apitest","password":"Test123!@#"}'

# Get profile (replace TOKEN with your JWT token)
curl -X GET http://localhost:8080/api/users/me \
  -H "Authorization: Bearer TOKEN"
```

## Next Steps

- Explore the dashboard at `/dashboard.html`
- View your profile at `/profile.html`
- Update your information
- Check out the API documentation in `README.md`

## Running Tests

```bash
# Run all tests
mvn test

# Run specific test
mvn test -Dtest=UserRepositoryTest

# Run with coverage
mvn clean test jacoco:report
```

## Stopping the Application

Press `Ctrl + C` in the terminal where the app is running.

## Need Help?

- Check `README.md` for detailed documentation
- Review `application.properties` for configuration options
- Check logs in the console for error messages
- Ensure MySQL is running and accessible

## Project Statistics

- **Backend Files**: 21 Java classes
- **Frontend Files**: 4 HTML, 1 CSS, 3 JS files
- **Test Files**: 5 test classes
- **Total Lines of Code**: ~3000+

Enjoy building with User Management Application!
