from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_fill_color(21, 101, 192)
        self.rect(0, 0, 210, 18, 'F')
        self.set_font('Helvetica', 'B', 11)
        self.set_text_color(255, 255, 255)
        self.set_xy(10, 4)
        self.cell(0, 10, 'User Management - Microservices Architecture Guide', ln=False)
        self.set_text_color(0, 0, 0)
        self.ln(18)

    def footer(self):
        self.set_y(-13)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(150, 150, 150)
        self.cell(0, 10, f'Page {self.page_no()}', align='C')
        self.set_text_color(0, 0, 0)

    def chapter_title(self, text):
        self.set_font('Helvetica', 'B', 14)
        self.set_text_color(21, 101, 192)
        self.set_fill_color(227, 242, 253)
        self.cell(0, 10, text, ln=True, fill=True)
        self.set_text_color(0, 0, 0)
        self.ln(2)

    def section_title(self, text):
        self.set_font('Helvetica', 'B', 11)
        self.set_text_color(13, 71, 161)
        self.cell(0, 8, text, ln=True)
        self.set_text_color(0, 0, 0)

    def body(self, text):
        self.set_font('Helvetica', '', 10)
        self.set_text_color(50, 50, 50)
        self.multi_cell(0, 6, text)
        self.set_text_color(0, 0, 0)
        self.ln(2)

    def bullet(self, text):
        self.set_font('Helvetica', '', 10)
        self.set_text_color(50, 50, 50)
        self.set_x(14)
        self.cell(5, 6, chr(45), ln=False)
        self.multi_cell(0, 6, text)
        self.set_text_color(0, 0, 0)

    def code_block(self, text):
        self.set_fill_color(245, 245, 245)
        self.set_draw_color(200, 200, 200)
        self.set_font('Courier', '', 8.5)
        self.set_text_color(30, 30, 30)
        self.multi_cell(0, 5.5, text, border=1, fill=True)
        self.set_text_color(0, 0, 0)
        self.set_font('Helvetica', '', 10)
        self.ln(2)

    def table_row(self, col1, col2, col3='', header=False):
        self.set_font('Helvetica', 'B' if header else '', 9)
        if header:
            self.set_fill_color(21, 101, 192)
            self.set_text_color(255, 255, 255)
        else:
            self.set_fill_color(250, 250, 250)
            self.set_text_color(40, 40, 40)
        fill = True
        if col3:
            self.cell(55, 7, col1, border=1, fill=fill)
            self.cell(65, 7, col2, border=1, fill=fill)
            self.cell(0, 7, col3, border=1, fill=fill, ln=True)
        else:
            self.cell(70, 7, col1, border=1, fill=fill)
            self.cell(0, 7, col2, border=1, fill=fill, ln=True)
        self.set_text_color(0, 0, 0)


pdf = PDF()
pdf.set_auto_page_break(auto=True, margin=18)
pdf.add_page()

# ─────────────────────────────────────────────
# COVER SECTION
# ─────────────────────────────────────────────
pdf.set_font('Helvetica', 'B', 22)
pdf.set_text_color(21, 101, 192)
pdf.ln(6)
pdf.cell(0, 14, 'Microservices Architecture', ln=True, align='C')
pdf.cell(0, 14, 'User Management Project', ln=True, align='C')
pdf.set_font('Helvetica', '', 11)
pdf.set_text_color(100, 100, 100)
pdf.cell(0, 8, 'A complete guide - Spring Boot 3 | JWT | H2 | Vanilla JS Frontend', ln=True, align='C')
pdf.set_text_color(0, 0, 0)
pdf.ln(6)

pdf.set_draw_color(21, 101, 192)
pdf.set_line_width(0.5)
pdf.line(10, pdf.get_y(), 200, pdf.get_y())
pdf.ln(8)

# ─────────────────────────────────────────────
# 1. OVERVIEW
# ─────────────────────────────────────────────
pdf.chapter_title('1. Project Overview')
pdf.body(
    'This project splits a monolithic User Management application into 4 independent microservices. '
    'Each service runs on its own port, has its own responsibility, and communicates through shared '
    'data (H2 database) and JWT tokens.'
)

pdf.section_title('Services at a Glance')
pdf.table_row('Service', 'Port', 'Responsibility', header=True)
pdf.table_row('registration-service', '8081', 'Create new user accounts')
pdf.table_row('auth-service', '8082', 'Login, password verify, issue JWT token')
pdf.table_row('user-service', '8083', 'Read / Update / Delete user data')
pdf.table_row('api-gateway', '8080', 'Route requests to correct service')
pdf.ln(4)

pdf.section_title('Technology Stack')
pdf.table_row('Technology', 'Purpose', header=False)
pdf.table_row('Spring Boot 3.2.1', 'Backend framework for all 3 services')
pdf.table_row('Spring Cloud Gateway', 'API gateway routing')
pdf.table_row('Spring Security', 'Auth, JWT filter, role-based access')
pdf.table_row('jjwt 0.12.3', 'JWT token generation and validation')
pdf.table_row('H2 File Database', 'Shared persistence (AUTO_SERVER=TRUE)')
pdf.table_row('BCryptPasswordEncoder', 'Secure password hashing (cost 12)')
pdf.table_row('Vanilla HTML/CSS/JS', 'Frontend - no framework')
pdf.ln(6)

# ─────────────────────────────────────────────
# 2. ARCHITECTURE DIAGRAM
# ─────────────────────────────────────────────
pdf.chapter_title('2. Architecture & Request Flow')
pdf.body('The frontend calls each microservice directly. All 3 backend services share one H2 file database.')
pdf.code_block(
    'Browser (Frontend - file://frontend/)\n'
    '    |\n'
    '    |-- Signup  -->  registration-service  (localhost:8081)\n'
    '    |-- Login   -->  auth-service           (localhost:8082)\n'
    '    |-- Profile -->  user-service           (localhost:8083)\n'
    '    |-- (opt.)  -->  api-gateway            (localhost:8080)\n'
    '                          |\n'
    '         +----------------+----------------+\n'
    '         |                |                |\n'
    '      :8081             :8082           :8083\n'
    '         |                |                |\n'
    '         +----------------+----------------+\n'
    '                          |\n'
    '              Shared H2 File Database\n'
    '         /task1/microservices/data/shared'
)

pdf.section_title('JWT Token Flow')
pdf.code_block(
    'User logs in via auth-service (8082)\n'
    '  --> auth-service issues a signed JWT token\n'
    '  --> Browser stores token in localStorage\n\n'
    'User visits profile/dashboard (user-service 8083)\n'
    '  --> Browser sends: Authorization: Bearer <token>\n'
    '  --> user-service verifies token signature (same secret)\n'
    '  --> Extracts username from token claims\n'
    '  --> Processes the request (no auth-service call needed)'
)
pdf.ln(4)

# ─────────────────────────────────────────────
# 3. REGISTRATION SERVICE
# ─────────────────────────────────────────────
pdf.chapter_title('3. registration-service  (Port 8081)')
pdf.body('Single responsibility: Accept signup requests and persist new users to the database.')

pdf.section_title('Endpoint')
pdf.code_block(
    'POST  /api/register/signup\n\n'
    'Request body:\n'
    '{\n'
    '  "username":    "john",\n'
    '  "email":       "john@example.com",\n'
    '  "password":    "secret123",\n'
    '  "firstName":   "John",        // optional\n'
    '  "lastName":    "Doe",         // optional\n'
    '  "phoneNumber": "9876543210"   // optional\n'
    '}\n\n'
    'Response (200):\n'
    '{ "message": "User registered successfully", "username": "john", "email": "..." }'
)

pdf.section_title('Internal Flow')
pdf.code_block(
    'Browser POST /api/register/signup\n'
    '  --> RegistrationController.signup()\n'
    '  --> RegistrationService.registerUser()\n'
    '        - existsByUsername?  --> 409 Conflict\n'
    '        - existsByEmail?     --> 409 Conflict\n'
    '        - BCrypt.encode(password)\n'
    '        - Save user (role = USER, isActive = true)\n'
    '  --> Return 200 success message'
)

pdf.section_title('Admin Seeding (DataInitializer)')
pdf.body(
    'On startup, DataInitializer runs once. If no user with username "admin" exists, '
    'it creates one with role = ADMIN.'
)
pdf.code_block(
    'Default Admin Credentials:\n'
    '  username : admin\n'
    '  password : admin123\n'
    '  email    : admin@admin.com\n'
    '  role     : ADMIN'
)

pdf.section_title('Key Files')
pdf.bullet('RegistrationController.java    - HTTP endpoint')
pdf.bullet('RegistrationService.java       - Business logic, password hashing')
pdf.bullet('DataInitializer.java           - Seeds admin on first startup')
pdf.bullet('SecurityConfig.java            - Permits /api/register/**, CORS open')
pdf.bullet('application.properties         - Port 8081, H2 ddl-auto=update')
pdf.ln(4)

# ─────────────────────────────────────────────
# 4. AUTH SERVICE
# ─────────────────────────────────────────────
pdf.chapter_title('4. auth-service  (Port 8082)')
pdf.body('Single responsibility: Verify user credentials and issue JWT tokens.')

pdf.section_title('Endpoints')
pdf.code_block(
    'POST  /api/auth/login\n'
    'Body: { "username": "john", "password": "secret123" }\n\n'
    'Response (200):\n'
    '{\n'
    '  "token":     "eyJhbGciOiJIUzUxMiJ9...",\n'
    '  "expiresIn": 86400000,\n'
    '  "user":      { id, username, email, role, ... }\n'
    '}\n\n'
    'GET  /api/auth/validate\n'
    'Header: Authorization: Bearer <token>\n'
    'Response: { "valid": true }'
)

pdf.section_title('Internal Flow')
pdf.code_block(
    'Browser POST /api/auth/login\n'
    '  --> AuthController.login()\n'
    '  --> AuthService.login()\n'
    '        - Find user by username OR email in shared H2 DB\n'
    '        - Not found?            --> 401 Invalid credentials\n'
    '        - BCrypt.matches()?     --> 401 if no match\n'
    '        - isActive == false?    --> 401 Account inactive\n'
    '        - JwtTokenProvider.generateToken(username, userId)\n'
    '  --> Return token + user info to browser\n'
    '  --> Browser stores: localStorage.setItem("token", ...)'
)

pdf.section_title('Key Files')
pdf.bullet('AuthController.java            - /login and /validate endpoints')
pdf.bullet('AuthService.java               - Credential verification logic')
pdf.bullet('JwtTokenProvider.java          - generateToken(), validateToken()')
pdf.bullet('SecurityConfig.java            - All auth endpoints are public')
pdf.bullet('application.properties         - Port 8082, H2 ddl-auto=validate')
pdf.ln(4)

# ─────────────────────────────────────────────
# 5. USER SERVICE
# ─────────────────────────────────────────────
pdf.chapter_title('5. user-service  (Port 8083)')
pdf.body(
    'Single responsibility: Manage user data. Every request must include a valid JWT token. '
    'Role-based access controls what each user can do.'
)

pdf.section_title('Endpoints')
pdf.code_block(
    'All endpoints require:  Authorization: Bearer <token>\n\n'
    'GET    /api/users/getUser                 --> own profile (no params)\n'
    'GET    /api/users/getUser?id=5            --> user by ID\n'
    'GET    /api/users/getUser?username=john   --> user by username\n'
    'GET    /api/users/getAllUsers             --> all users (ADMIN only)\n'
    'PUT    /api/users/updateUser              --> update own profile\n'
    'DELETE /api/users/deleteUser?id=5        --> delete a user (ADMIN only)\n'
    'DELETE /api/users/deleteMyAccount        --> delete own account'
)

pdf.section_title('Role-Based Access')
pdf.table_row('Endpoint', 'USER', 'ADMIN', header=True)
pdf.table_row('getUser (own)', 'YES', 'YES')
pdf.table_row('getUser?id / ?username', 'YES', 'YES')
pdf.table_row('getAllUsers', 'NO', 'YES')
pdf.table_row('updateUser (own)', 'YES', 'YES')
pdf.table_row('deleteUser?id', 'NO', 'YES')
pdf.table_row('deleteMyAccount', 'YES', 'YES')
pdf.ln(4)

pdf.section_title('Internal Flow (JWT Filter)')
pdf.code_block(
    'Browser request + Authorization: Bearer <token>\n'
    '  --> JwtAuthenticationFilter intercepts\n'
    '  --> JwtTokenProvider.validateToken(token)\n'
    '        - Invalid / expired?  --> 401 Unauthorized\n'
    '  --> Extract username from token claims\n'
    '  --> UserDetailsServiceImpl loads user from DB\n'
    '  --> Set Authentication in SecurityContext\n'
    '  --> Request reaches UserController\n'
    '  --> UserService performs DB operation\n'
    '  --> Return result'
)

pdf.section_title('Key Files')
pdf.bullet('UserController.java            - All 5 REST endpoints')
pdf.bullet('UserService.java               - CRUD logic, validations')
pdf.bullet('JwtAuthenticationFilter.java   - Validates token on every request')
pdf.bullet('SecurityConfig.java            - deleteUser requires ADMIN role')
pdf.bullet('application.properties         - Port 8083, H2 ddl-auto=validate')
pdf.ln(4)

# ─────────────────────────────────────────────
# 6. API GATEWAY
# ─────────────────────────────────────────────
pdf.chapter_title('6. api-gateway  (Port 8080)')
pdf.body(
    'The gateway is a single entry point for all requests. It inspects the URL path and '
    'forwards the request to the correct microservice. No business logic lives here.'
)

pdf.section_title('Routing Rules')
pdf.code_block(
    'localhost:8080/api/register/**  -->  registration-service (8081)\n'
    'localhost:8080/api/auth/**      -->  auth-service (8082)\n'
    'localhost:8080/api/users/**     -->  user-service (8083)'
)

pdf.body(
    'The frontend currently calls each service directly (bypassing the gateway). '
    'The gateway is useful when deploying to production with a single public domain.'
)

pdf.section_title('Key File')
pdf.bullet('application.yml  - All route definitions and CORS config')
pdf.ln(4)

# ─────────────────────────────────────────────
# 7. SHARED DATABASE
# ─────────────────────────────────────────────
pdf.chapter_title('7. Shared H2 Database')
pdf.body(
    'All 3 backend services share one H2 file. AUTO_SERVER=TRUE allows multiple JVM processes '
    'to connect simultaneously without locking.'
)

pdf.code_block(
    'Connection URL (all 3 services):\n'
    'jdbc:h2:file:/Users/mac/task1/microservices/data/shared;AUTO_SERVER=TRUE\n\n'
    'registration-service:  spring.jpa.hibernate.ddl-auto=update   (creates tables)\n'
    'auth-service:          spring.jpa.hibernate.ddl-auto=validate  (reads only)\n'
    'user-service:          spring.jpa.hibernate.ddl-auto=validate  (reads + writes)'
)

pdf.section_title('Users Table Schema')
pdf.code_block(
    'CREATE TABLE users (\n'
    '  id           BIGINT AUTO_INCREMENT PRIMARY KEY,\n'
    '  username     VARCHAR(50)  NOT NULL UNIQUE,\n'
    '  email        VARCHAR(100) NOT NULL UNIQUE,\n'
    '  password     VARCHAR(255) NOT NULL,       -- BCrypt hash\n'
    '  first_name   VARCHAR(50),\n'
    '  last_name    VARCHAR(50),\n'
    '  phone_number VARCHAR(20),\n'
    '  role         VARCHAR(10)  NOT NULL DEFAULT "USER",\n'
    '  is_active    BOOLEAN      DEFAULT TRUE,\n'
    '  created_at   TIMESTAMP    NOT NULL,\n'
    '  updated_at   TIMESTAMP\n'
    ');'
)
pdf.ln(4)

# ─────────────────────────────────────────────
# 8. FRONTEND
# ─────────────────────────────────────────────
pdf.chapter_title('8. Frontend (Vanilla HTML/CSS/JS)')
pdf.body('4 HTML pages call the microservices directly using fetch(). No build step required - open in a browser.')

pdf.section_title('Pages & Files')
pdf.table_row('File', 'Purpose', header=False)
pdf.table_row('index.html + auth.js', 'Login form -> auth-service (8082)')
pdf.table_row('signup.html + signup.js', 'Register form -> registration-service (8081)')
pdf.table_row('dashboard.html + dashboard.js', 'View all users, search by ID/username')
pdf.table_row('profile.html + profile.js', 'View/edit/delete own profile')
pdf.table_row('js/config.js', 'API URLs and shared helpers')
pdf.table_row('css/style.css', 'All styles')
pdf.ln(4)

pdf.section_title('config.js - API URLs')
pdf.code_block(
    'const REGISTRATION_BASE = "http://localhost:8081";\n'
    'const AUTH_BASE         = "http://localhost:8082";\n'
    'const USER_BASE         = "http://localhost:8083";\n\n'
    'const API = {\n'
    '    SIGNUP:            `${REGISTRATION_BASE}/api/register/signup`,\n'
    '    LOGIN:             `${AUTH_BASE}/api/auth/login`,\n'
    '    VALIDATE:          `${AUTH_BASE}/api/auth/validate`,\n'
    '    GET_USER:          `${USER_BASE}/api/users/getUser`,\n'
    '    GET_ALL_USERS:     `${USER_BASE}/api/users/getAllUsers`,\n'
    '    UPDATE_USER:       `${USER_BASE}/api/users/updateUser`,\n'
    '    DELETE_USER:       `${USER_BASE}/api/users/deleteUser`,\n'
    '    DELETE_MY_ACCOUNT: `${USER_BASE}/api/users/deleteMyAccount`,\n'
    '};'
)

pdf.section_title('Dashboard Search Feature')
pdf.body(
    'The dashboard has a search bar that lets you find a user by username or numeric ID. '
    'The result is highlighted in blue.'
)
pdf.code_block(
    'Search by username:  GET /api/users/getUser?username=john\n'
    'Search by ID:        GET /api/users/getUser?id=3\n'
    'Press Enter or click Search button to query.\n'
    'Click Clear to restore the full user list.'
)
pdf.ln(4)

# ─────────────────────────────────────────────
# 9. HOW TO RUN
# ─────────────────────────────────────────────
pdf.chapter_title('9. How to Run the Project')

pdf.section_title('Start Each Service (separate terminals)')
pdf.code_block(
    '# Terminal 1 - registration-service\n'
    'cd src/main/java/microservices/registration-service\n'
    'mvn spring-boot:run\n\n'
    '# Terminal 2 - auth-service\n'
    'cd src/main/java/microservices/auth-service\n'
    'mvn spring-boot:run\n\n'
    '# Terminal 3 - user-service\n'
    'cd src/main/java/microservices/user-service\n'
    'mvn spring-boot:run\n\n'
    '# Terminal 4 - api-gateway (optional)\n'
    'cd src/main/java/microservices/api-gateway\n'
    'mvn spring-boot:run'
)

pdf.section_title('Open Frontend')
pdf.code_block(
    '# Open directly in browser - no server needed\n'
    'open src/main/java/microservices/frontend/index.html\n\n'
    '# Or double-click index.html in Finder'
)

pdf.section_title('Which Services Do You Need?')
pdf.table_row('Task', 'Services Required', header=False)
pdf.table_row('Signup only', 'registration-service (8081)')
pdf.table_row('Login only', 'auth-service (8082)')
pdf.table_row('Profile / Dashboard', 'auth-service + user-service')
pdf.table_row('Full app', 'All 3 services')
pdf.table_row('Use via gateway', 'All 3 + api-gateway')
pdf.ln(4)

pdf.section_title('Default Login Credentials')
pdf.code_block(
    'Admin:  username=admin    password=admin123\n'
    '        (auto-created by DataInitializer on first registration-service startup)\n\n'
    'Users:  register via signup page - all get role=USER by default'
)

# ─────────────────────────────────────────────
# 10. COMMON ERRORS & FIXES
# ─────────────────────────────────────────────
pdf.chapter_title('10. Common Errors & Fixes')

pdf.section_title('Cannot connect to server (CORS error)')
pdf.code_block(
    'Cause:  SecurityConfig using setAllowedOrigins() instead of setAllowedOriginPatterns()\n'
    'Fix:    Use setAllowedOriginPatterns(Arrays.asList("*")) in each SecurityConfig.java\n'
    '        Then restart the service.'
)

pdf.section_title('H2 AUTO_SERVER + DB_CLOSE_ON_EXIT error')
pdf.code_block(
    'Cause:  application.properties has both AUTO_SERVER=TRUE and DB_CLOSE_ON_EXIT=FALSE\n'
    'Fix:    Remove DB_CLOSE_ON_EXIT=FALSE - keep only AUTO_SERVER=TRUE\n'
    '        spring.datasource.url=jdbc:h2:file:/path/shared;AUTO_SERVER=TRUE'
)

pdf.section_title('Admin cannot login')
pdf.code_block(
    'Cause:  All signup registrations create role=USER. No admin existed in DB.\n'
    'Fix:    DataInitializer.java seeds admin on registration-service startup.\n'
    '        Credentials: username=admin / password=admin123'
)

pdf.section_title('Login works but dashboard shows 401')
pdf.code_block(
    'Cause:  Token not being sent or user-service not running.\n'
    'Fix:    Make sure user-service (8083) is running.\n'
    '        Check browser localStorage for "token" key.'
)

pdf.output('/Users/mac/task1/Microservice_Guide_v2.pdf')
print("PDF generated successfully.")
