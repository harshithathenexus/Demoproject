# User Management Web Application

A full-stack User Management application built with Java Spring Boot (Backend) and Vanilla HTML/CSS/JavaScript (Frontend), featuring JWT-based authentication and MySQL database.

## Features

- User Registration (Signup)
- User Authentication (Login with JWT)
- User Profile Management (View/Update)
- Account Deletion
- Secure password hashing (BCrypt)
- JWT token-based authentication
- Input validation (Frontend & Backend)
- Responsive UI design

## Technology Stack

### Backend
- Java 17
- Spring Boot 3.2.1
- Spring Security
- Spring Data JPA
- MySQL Database
- JWT (JSON Web Tokens) - jjwt 0.12.3
- Lombok
- Maven

### Frontend
- HTML5
- CSS3
- Vanilla JavaScript
- No external frameworks

## Project Structure

```
task1/
├── src/
│   ├── main/
│   │   ├── java/com/usermgmt/
│   │   │   ├── config/
│   │   │   │   └── SecurityConfig.java
│   │   │   ├── controller/
│   │   │   │   ├── AuthController.java
│   │   │   │   └── UserController.java
│   │   │   ├── dto/
│   │   │   │   ├── AuthResponse.java
│   │   │   │   ├── LoginRequest.java
│   │   │   │   ├── SignupRequest.java
│   │   │   │   ├── UserResponse.java
│   │   │   │   └── UserUpdateRequest.java
│   │   │   ├── entity/
│   │   │   │   └── User.java
│   │   │   ├── exception/
│   │   │   │   ├── GlobalExceptionHandler.java
│   │   │   │   ├── InvalidCredentialsException.java
│   │   │   │   ├── UserAlreadyExistsException.java
│   │   │   │   └── UserNotFoundException.java
│   │   │   ├── repository/
│   │   │   │   └── UserRepository.java
│   │   │   ├── security/
│   │   │   │   ├── JwtAuthenticationFilter.java
│   │   │   │   ├── JwtTokenProvider.java
│   │   │   │   └── UserDetailsServiceImpl.java
│   │   │   ├── service/
│   │   │   │   ├── AuthService.java
│   │   │   │   └── UserService.java
│   │   │   └── UserManagementApplication.java
│   │   └── resources/
│   │       ├── static/
│   │       │   ├── css/
│   │       │   │   └── style.css
│   │       │   ├── js/
│   │       │   │   ├── auth.js
│   │       │   │   ├── profile.js
│   │       │   │   └── utils.js
│   │       │   ├── dashboard.html
│   │       │   ├── index.html
│   │       │   ├── profile.html
│   │       │   └── signup.html
│   │       └── application.properties
│   └── test/
│       └── java/com/usermgmt/
│           ├── controller/
│           ├── repository/
│           ├── service/
│           └── AuthenticationIntegrationTest.java
└── pom.xml
```

## Prerequisites

- Java 17 or higher
- Maven 3.6+
- MySQL 8.0+
- A modern web browser

## Database Setup

1. Install and start MySQL server

2. Create the database:
```sql
CREATE DATABASE user_management_db;
```

3. The application will automatically create the tables on first run (using `spring.jpa.hibernate.ddl-auto=update`)

### Optional: Manual Table Creation

```sql
CREATE TABLE users (
    id BIGINT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50) NOT NULL UNIQUE,
    email VARCHAR(100) NOT NULL UNIQUE,
    password VARCHAR(255) NOT NULL,
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    phone_number VARCHAR(20),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE
);
```

## Configuration

Update `src/main/resources/application.properties` with your MySQL credentials:

```properties
spring.datasource.username=root
spring.datasource.password=your_password
```

For production, update the JWT secret:
```properties
jwt.secret=your-256-bit-secret-key
```

## Build and Run

### Using Maven

1. Build the project:
```bash
mvn clean package
```

2. Run the application:
```bash
mvn spring-boot:run
```

Or run the JAR file:
```bash
java -jar target/task1-1.0-SNAPSHOT.jar
```

### The application will start on `http://localhost:8080`

## Testing

Run all tests:
```bash
mvn test
```

Run specific test class:
```bash
mvn test -Dtest=UserRepositoryTest
```

## API Endpoints

### Authentication Endpoints (Public)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/auth/signup` | Register a new user |
| POST | `/api/auth/login` | Authenticate user and get JWT token |
| GET | `/api/auth/validate` | Validate JWT token |

### User Management Endpoints (Protected)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/users/me` | Get current user profile |
| PUT | `/api/users/me` | Update current user profile |
| DELETE | `/api/users/me` | Delete current user account |

### Example API Requests

#### Signup
```bash
curl -X POST http://localhost:8080/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "email": "john@example.com",
    "password": "Test123!@#",
    "firstName": "John",
    "lastName": "Doe",
    "phoneNumber": "+1234567890"
  }'
```

#### Login
```bash
curl -X POST http://localhost:8080/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "password": "Test123!@#"
  }'
```

#### Get Profile (with token)
```bash
curl -X GET http://localhost:8080/api/users/me \
  -H "Authorization: Bearer YOUR_JWT_TOKEN"
```

#### Update Profile
```bash
curl -X PUT http://localhost:8080/api/users/me \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "firstName": "Jane",
    "lastName": "Smith",
    "email": "jane@example.com",
    "phoneNumber": "+1987654321"
  }'
```

## Usage

1. Open your browser and navigate to `http://localhost:8080`
2. Click "Sign up" to create a new account
3. Fill in the registration form (password must contain uppercase, lowercase, digit, and special character)
4. After registration, you'll be automatically logged in and redirected to the dashboard
5. Navigate to "Profile" to view and update your information
6. Use the "Logout" button to sign out

## Security Features

- **Password Hashing**: BCrypt with 12 rounds
- **JWT Authentication**: HS256 algorithm, 1-hour token expiration
- **Input Validation**: Both frontend and backend validation
- **SQL Injection Prevention**: JPA with PreparedStatements
- **CORS Configuration**: Controlled cross-origin requests
- **Stateless Sessions**: JWT-based authentication (no server-side sessions)

## Password Requirements

- Minimum 8 characters
- At least one uppercase letter
- At least one lowercase letter
- At least one digit
- At least one special character (@$!%*?&#)

## Troubleshooting

### Application won't start
- Check if MySQL is running
- Verify database credentials in `application.properties`
- Ensure port 8080 is not in use

### Cannot login after signup
- Check server logs for errors
- Verify password meets all requirements
- Ensure JWT secret is properly configured

### Tests failing
- H2 database is used for tests (no MySQL required)
- Run `mvn clean test` to ensure clean build

## Development

### Running in Development Mode

The application includes SQL logging enabled for development. To disable it, update `application.properties`:

```properties
logging.level.org.hibernate.SQL=INFO
logging.level.org.hibernate.type.descriptor.sql.BasicBinder=INFO
```

## Future Enhancements

- Password reset functionality
- Email verification
- Role-based access control (RBAC)
- Profile picture upload
- Two-factor authentication (2FA)
- Activity logging
- Admin dashboard

## License

This project is for educational purposes.
