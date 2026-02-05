#!/usr/bin/env python3
"""
Generate a clean, professional PDF-ready HTML from simplified architecture
"""

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>User Management System - Architecture Guide</title>
    <style>
        @page {
            size: A4;
            margin: 12mm;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: 'Helvetica Neue', Arial, sans-serif;
            line-height: 1.5;
            color: #2c3e50;
            background: white;
            padding: 15px;
            max-width: 210mm;
            margin: 0 auto;
            font-size: 11pt;
        }

        h1 {
            font-size: 24pt;
            margin: 20px 0 10px 0;
            padding: 12px 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 8px;
            text-align: center;
            page-break-before: always;
            page-break-after: avoid;
        }

        h1:first-of-type {
            page-break-before: avoid;
        }

        h2 {
            font-size: 16pt;
            margin: 18px 0 10px 0;
            padding: 8px 12px;
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
            color: white;
            border-radius: 5px;
            page-break-after: avoid;
        }

        h3 {
            font-size: 13pt;
            margin: 12px 0 6px 0;
            padding: 6px 10px;
            background: #e8f4f8;
            border-left: 4px solid #3498db;
            color: #2c3e50;
            page-break-after: avoid;
        }

        p {
            margin: 6px 0;
        }

        pre {
            background: #2d3748;
            color: #e2e8f0;
            padding: 12px;
            border-radius: 6px;
            margin: 10px 0;
            font-family: 'Consolas', 'Monaco', monospace;
            font-size: 9pt;
            line-height: 1.4;
            overflow-x: auto;
            page-break-inside: avoid;
        }

        code {
            background: #f7fafc;
            color: #d63384;
            padding: 2px 5px;
            border-radius: 3px;
            font-family: 'Consolas', monospace;
            font-size: 9.5pt;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            margin: 12px 0;
            font-size: 10pt;
            page-break-inside: avoid;
        }

        table th {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 8px;
            text-align: left;
            font-weight: 600;
            border: 1px solid #5a67d8;
        }

        table td {
            padding: 7px 8px;
            border: 1px solid #cbd5e0;
            vertical-align: top;
        }

        table tr:nth-child(even) {
            background: #f7fafc;
        }

        table tr:hover {
            background: #edf2f7;
        }

        /* Color-coded text */
        .green { color: #28a745; font-weight: bold; }
        .blue { color: #007bff; font-weight: bold; }
        .yellow { color: #ffc107; font-weight: bold; }
        .red { color: #dc3545; font-weight: bold; }
        .purple { color: #6f42c1; font-weight: bold; }
        .orange { color: #fd7e14; font-weight: bold; }

        /* Badge styles */
        .badge {
            display: inline-block;
            padding: 3px 8px;
            border-radius: 12px;
            font-size: 9pt;
            font-weight: 600;
            margin-right: 5px;
        }

        .badge-success { background: #d4edda; color: #155724; }
        .badge-primary { background: #cce5ff; color: #004085; }
        .badge-warning { background: #fff3cd; color: #856404; }
        .badge-danger { background: #f8d7da; color: #721c24; }
        .badge-info { background: #d1ecf1; color: #0c5460; }

        hr {
            border: none;
            border-top: 2px solid #e2e8f0;
            margin: 15px 0;
        }

        .text-center {
            text-align: center;
        }

        .highlight-box {
            background: #fff5e6;
            border-left: 4px solid #ff9800;
            padding: 10px 15px;
            margin: 10px 0;
            border-radius: 4px;
        }

        @media print {
            body { padding: 0; }
            h1, h2, h3 { page-break-after: avoid; }
            table, pre, .highlight-box { page-break-inside: avoid; }
        }
    </style>
</head>
<body>

<h1>🏗️ User Management System<br>Architecture Guide</h1>

<hr>

<h2>📐 SYSTEM ARCHITECTURE (Page 1)</h2>

<h3>3-Layer Architecture</h3>

<pre>
┌─────────────────────────────────────────────────────┐
│         <span class="blue">REACT FRONTEND</span> (Port 3000)            │
│  Components: Login, Signup, UserList, UserProfile   │
└─────────────────────────────────────────────────────┘
                    ↕️ REST API
┌─────────────────────────────────────────────────────┐
│      <span class="orange">SPRING BOOT BACKEND</span> (Port 8080)        │
│  • JWT Authentication                               │
│  • Controllers → Services → Repositories            │
│  • Role-Based Access (USER, ADMIN)                  │
└─────────────────────────────────────────────────────┘
                    ↕️ JDBC
┌─────────────────────────────────────────────────────┐
│        <span class="purple">H2 DATABASE</span> (In-Memory)                │
│  Table: users                                       │
│  Default Admin: admin / admin123                    │
└─────────────────────────────────────────────────────┘
</pre>

<h3>Key Technologies</h3>
<table>
    <tr>
        <th>Layer</th>
        <th>Technologies</th>
    </tr>
    <tr>
        <td><strong>Frontend</strong></td>
        <td>React 18, Axios, CSS3 (Responsive)</td>
    </tr>
    <tr>
        <td><strong>Backend</strong></td>
        <td>Spring Boot 3.2.1, Spring Security, JWT (JJWT 0.12.3)</td>
    </tr>
    <tr>
        <td><strong>Database</strong></td>
        <td>H2 In-Memory, JPA/Hibernate</td>
    </tr>
    <tr>
        <td><strong>Security</strong></td>
        <td>BCrypt (12 rounds), Role-Based Access Control</td>
    </tr>
</table>

<hr>

<h2>🎨 COLOR LEGEND</h2>

<table>
    <tr>
        <th>Color</th>
        <th>Meaning</th>
        <th>Used For</th>
    </tr>
    <tr>
        <td><span class="badge badge-success">🟢 GREEN</span></td>
        <td>Success</td>
        <td>Successful operations, completed tasks</td>
    </tr>
    <tr>
        <td><span class="badge badge-primary">🔵 BLUE</span></td>
        <td>Action</td>
        <td>User actions, input, clicks</td>
    </tr>
    <tr>
        <td><span class="badge badge-warning">🟡 YELLOW</span></td>
        <td>Check</td>
        <td>Validations, decisions, conditions</td>
    </tr>
    <tr>
        <td><span class="badge badge-danger">🔴 RED</span></td>
        <td>Error</td>
        <td>Failures, errors, rejections</td>
    </tr>
    <tr>
        <td><span class="badge" style="background: #e2d9f3; color: #5a2d82;">🟣 PURPLE</span></td>
        <td>Database</td>
        <td>Database operations, queries</td>
    </tr>
    <tr>
        <td><span class="badge" style="background: #ffe5d0; color: #cc5200;">🟠 ORANGE</span></td>
        <td>Security</td>
        <td>Authentication, authorization</td>
    </tr>
</table>

<hr style="page-break-after: always;">

<h2>📋 FLOW DIAGRAM 1: USER SIGNUP</h2>

<table>
    <tr>
        <th>Step</th>
        <th>Action</th>
        <th>Result</th>
    </tr>
    <tr>
        <td class="blue">🔵 1</td>
        <td>User fills signup form</td>
        <td>Form data collected</td>
    </tr>
    <tr>
        <td class="blue">🔵 2</td>
        <td>Click "Sign Up" button</td>
        <td>Submit to backend</td>
    </tr>
    <tr>
        <td class="yellow">🟡 3</td>
        <td>Validate: passwords match?</td>
        <td>If NO → <span class="red">🔴 Show error</span></td>
    </tr>
    <tr>
        <td class="orange">🟠 4</td>
        <td>POST /api/auth/signup</td>
        <td>Send to server</td>
    </tr>
    <tr>
        <td class="yellow">🟡 5</td>
        <td>Check: username/email unique?</td>
        <td>If NO → <span class="red">🔴 "Already exists"</span></td>
    </tr>
    <tr>
        <td class="purple">🟣 6</td>
        <td>Hash password with BCrypt</td>
        <td>Secure password created</td>
    </tr>
    <tr>
        <td class="purple">🟣 7</td>
        <td>Save user (role=USER)</td>
        <td>Store in database</td>
    </tr>
    <tr>
        <td class="green">🟢 8</td>
        <td>Return success message</td>
        <td>"User registered successfully"</td>
    </tr>
    <tr>
        <td class="green">🟢 9</td>
        <td>Redirect to login page</td>
        <td>Done!</td>
    </tr>
</table>

<div class="highlight-box">
    <strong>Quick Summary:</strong> User fills form → Validate → Hash password → Save to DB → Redirect to login
</div>

<hr>

<h2>📋 FLOW DIAGRAM 2: USER LOGIN</h2>

<table>
    <tr>
        <th>Step</th>
        <th>Action</th>
        <th>Result</th>
    </tr>
    <tr>
        <td class="blue">🔵 1</td>
        <td>User enters username + password</td>
        <td>Credentials collected</td>
    </tr>
    <tr>
        <td class="blue">🔵 2</td>
        <td>Click "Login" button</td>
        <td>Submit to backend</td>
    </tr>
    <tr>
        <td class="orange">🟠 3</td>
        <td>POST /api/auth/login</td>
        <td>Send credentials to server</td>
    </tr>
    <tr>
        <td class="yellow">🟡 4</td>
        <td>Find user in database</td>
        <td>If NOT FOUND → <span class="red">🔴 "Invalid credentials"</span></td>
    </tr>
    <tr>
        <td class="yellow">🟡 5</td>
        <td>Compare passwords (BCrypt)</td>
        <td>If WRONG → <span class="red">🔴 "Invalid credentials"</span></td>
    </tr>
    <tr>
        <td class="yellow">🟡 6</td>
        <td>Check account active?</td>
        <td>If NO → <span class="red">🔴 "Account inactive"</span></td>
    </tr>
    <tr>
        <td class="orange">🟠 7</td>
        <td>Generate JWT token (24h validity)</td>
        <td>Token created with user info</td>
    </tr>
    <tr>
        <td class="green">🟢 8</td>
        <td>Return token + user info</td>
        <td>Login successful</td>
    </tr>
    <tr>
        <td class="green">🟢 9</td>
        <td>Store token in localStorage</td>
        <td>Save for future API requests</td>
    </tr>
    <tr>
        <td class="green">🟢 10</td>
        <td>Redirect to user list</td>
        <td>Done!</td>
    </tr>
</table>

<div class="highlight-box">
    <strong>Quick Summary:</strong> Enter credentials → Validate → Generate JWT → Store token → Redirect to dashboard
</div>

<hr style="page-break-after: always;">

<h2>📋 FLOW DIAGRAM 3: VIEW ALL USERS</h2>

<table>
    <tr>
        <th>Step</th>
        <th>Action</th>
        <th>Result</th>
    </tr>
    <tr>
        <td class="blue">🔵 1</td>
        <td>User clicks "Users" menu</td>
        <td>Navigate to users page</td>
    </tr>
    <tr>
        <td class="orange">🟠 2</td>
        <td>GET /api/users/getAllUsers</td>
        <td>Request sent with JWT token in header</td>
    </tr>
    <tr>
        <td class="yellow">🟡 3</td>
        <td>Check JWT token present?</td>
        <td>If NO → <span class="red">🔴 401 Unauthorized</span></td>
    </tr>
    <tr>
        <td class="yellow">🟡 4</td>
        <td>Validate token signature</td>
        <td>If INVALID → <span class="red">🔴 401 Unauthorized</span></td>
    </tr>
    <tr>
        <td class="yellow">🟡 5</td>
        <td>Check token expired?</td>
        <td>If YES → <span class="red">🔴 401 Unauthorized</span></td>
    </tr>
    <tr>
        <td class="orange">🟠 6</td>
        <td>Extract username & role from token</td>
        <td>Get authenticated user info</td>
    </tr>
    <tr>
        <td class="purple">🟣 7</td>
        <td>Fetch all users from database</td>
        <td>Query executed</td>
    </tr>
    <tr>
        <td class="green">🟢 8</td>
        <td>Return list of users</td>
        <td>Send data to frontend</td>
    </tr>
    <tr>
        <td class="green">🟢 9</td>
        <td>Display users in table</td>
        <td>Show all user information</td>
    </tr>
    <tr>
        <td class="green">🟢 10</td>
        <td>Show delete button if ADMIN</td>
        <td>Admin sees delete option, USER doesn't</td>
    </tr>
</table>

<div class="highlight-box">
    <strong>Quick Summary:</strong> Click users → Validate JWT → Fetch from DB → Display table (with delete button for admins)
</div>

<hr>

<h2>📋 FLOW DIAGRAM 4: DELETE USER (Admin Only)</h2>

<table>
    <tr>
        <th>Step</th>
        <th>Action</th>
        <th>Result</th>
    </tr>
    <tr>
        <td class="blue">🔵 1</td>
        <td>Admin clicks delete button</td>
        <td>Select user to delete</td>
    </tr>
    <tr>
        <td class="blue">🔵 2</td>
        <td>Confirm deletion dialog</td>
        <td>Click "Yes" to proceed</td>
    </tr>
    <tr>
        <td class="orange">🟠 3</td>
        <td>DELETE /api/users/deleteUser?id=5</td>
        <td>Request sent with JWT token</td>
    </tr>
    <tr>
        <td class="yellow">🟡 4</td>
        <td>Validate JWT token</td>
        <td>If INVALID → <span class="red">🔴 401 Unauthorized</span></td>
    </tr>
    <tr>
        <td class="yellow">🟡 5</td>
        <td>Check user role = ADMIN?</td>
        <td>If NO → <span class="red">🔴 403 "Access Denied"</span></td>
    </tr>
    <tr>
        <td class="yellow">🟡 6</td>
        <td>Check user ID provided?</td>
        <td>If NO → <span class="red">🔴 400 "ID required"</span></td>
    </tr>
    <tr>
        <td class="purple">🟣 7</td>
        <td>Find user in database</td>
        <td>If NOT FOUND → <span class="red">🔴 404 "User not found"</span></td>
    </tr>
    <tr>
        <td class="purple">🟣 8</td>
        <td>Delete user from database</td>
        <td>User removed</td>
    </tr>
    <tr>
        <td class="green">🟢 9</td>
        <td>Return success message</td>
        <td>"User deleted successfully"</td>
    </tr>
    <tr>
        <td class="green">🟢 10</td>
        <td>Refresh user list</td>
        <td>Table updated without deleted user</td>
    </tr>
</table>

<div class="highlight-box">
    <strong>Quick Summary:</strong> Click delete → Confirm → Check if ADMIN → Delete from DB → Refresh list
</div>

<hr style="page-break-after: always;">

<h2>📋 FLOW DIAGRAM 5: UPDATE PROFILE</h2>

<table>
    <tr>
        <th>Step</th>
        <th>Action</th>
        <th>Result</th>
    </tr>
    <tr>
        <td class="blue">🔵 1</td>
        <td>User edits profile fields</td>
        <td>Change name, email, phone</td>
    </tr>
    <tr>
        <td class="blue">🔵 2</td>
        <td>Click "Save Changes"</td>
        <td>Submit updates</td>
    </tr>
    <tr>
        <td class="yellow">🟡 3</td>
        <td>Validate email & phone format</td>
        <td>If INVALID → <span class="red">🔴 Show errors</span></td>
    </tr>
    <tr>
        <td class="orange">🟠 4</td>
        <td>PUT /api/users/updateUser</td>
        <td>Send update request with JWT</td>
    </tr>
    <tr>
        <td class="yellow">🟡 5</td>
        <td>Validate JWT token</td>
        <td>If INVALID → <span class="red">🔴 401 Unauthorized</span></td>
    </tr>
    <tr>
        <td class="yellow">🟡 6</td>
        <td>Check: own profile OR admin?</td>
        <td>If NO → <span class="red">🔴 403 "Cannot update"</span></td>
    </tr>
    <tr>
        <td class="yellow">🟡 7</td>
        <td>Check email unique?</td>
        <td>If DUPLICATE → <span class="red">🔴 "Email exists"</span></td>
    </tr>
    <tr>
        <td class="purple">🟣 8</td>
        <td>Update user in database</td>
        <td>Changes saved</td>
    </tr>
    <tr>
        <td class="green">🟢 9</td>
        <td>Return updated user data</td>
        <td>Success response</td>
    </tr>
    <tr>
        <td class="green">🟢 10</td>
        <td>Show success message</td>
        <td>"Profile updated!"</td>
    </tr>
</table>

<div class="highlight-box">
    <strong>Quick Summary:</strong> Edit fields → Validate → Check permissions → Update DB → Show success
</div>

<hr>

<h2>🔐 JWT TOKEN EXPLAINED</h2>

<h3>Token Structure</h3>

<pre>
<span class="orange">HEADER</span>.<span class="blue">PAYLOAD</span>.<span class="green">SIGNATURE</span>

<span class="orange">Header:</span>  { "alg": "HS512", "typ": "JWT" }

<span class="blue">Payload:</span> {
            "sub": "john",          ← username
            "userId": 1,            ← user ID
            "role": "ADMIN",        ← user role
            "iat": 1706623200,      ← issued at
            "exp": 1706709600       ← expires (24h)
          }

<span class="green">Signature:</span> HMACSHA512(header + payload + secret_key)
</pre>

<h3>Token Lifecycle</h3>

<table>
    <tr>
        <th>When</th>
        <th>What Happens</th>
    </tr>
    <tr>
        <td><strong>At Login</strong></td>
        <td>Server generates JWT with user info (username, role, expiry)</td>
    </tr>
    <tr>
        <td><strong>Stored</strong></td>
        <td>Frontend saves token in localStorage</td>
    </tr>
    <tr>
        <td><strong>Every API Call</strong></td>
        <td>Sent in header: <code>Authorization: Bearer &lt;token&gt;</code></td>
    </tr>
    <tr>
        <td><strong>On Server</strong></td>
        <td>Validated: signature check + expiration check (24 hours)</td>
    </tr>
    <tr>
        <td><strong>On Logout</strong></td>
        <td>Frontend removes token from localStorage</td>
    </tr>
    <tr>
        <td><strong>On Expiry</strong></td>
        <td>Server returns 401, user must login again</td>
    </tr>
</table>

<hr style="page-break-after: always;">

<h2>🗄️ DATABASE SCHEMA</h2>

<h3>Users Table</h3>

<table>
    <tr>
        <th>Column</th>
        <th>Type</th>
        <th>Description</th>
    </tr>
    <tr>
        <td><code>id</code></td>
        <td>BIGINT</td>
        <td>Primary key (auto-increment)</td>
    </tr>
    <tr>
        <td><code>username</code></td>
        <td>VARCHAR(50)</td>
        <td>Unique username</td>
    </tr>
    <tr>
        <td><code>email</code></td>
        <td>VARCHAR(100)</td>
        <td>Unique email address</td>
    </tr>
    <tr>
        <td><code>password</code></td>
        <td>VARCHAR(255)</td>
        <td>BCrypt hashed password</td>
    </tr>
    <tr>
        <td><code>first_name</code></td>
        <td>VARCHAR(50)</td>
        <td>User's first name</td>
    </tr>
    <tr>
        <td><code>last_name</code></td>
        <td>VARCHAR(50)</td>
        <td>User's last name</td>
    </tr>
    <tr>
        <td><code>phone_number</code></td>
        <td>VARCHAR(15)</td>
        <td>Contact phone number</td>
    </tr>
    <tr>
        <td><code>role</code></td>
        <td>VARCHAR(20)</td>
        <td>'USER' or 'ADMIN'</td>
    </tr>
    <tr>
        <td><code>is_active</code></td>
        <td>BOOLEAN</td>
        <td>Account active status (true/false)</td>
    </tr>
    <tr>
        <td><code>created_at</code></td>
        <td>TIMESTAMP</td>
        <td>Registration timestamp</td>
    </tr>
    <tr>
        <td><code>updated_at</code></td>
        <td>TIMESTAMP</td>
        <td>Last update timestamp</td>
    </tr>
</table>

<h3>Sample Data</h3>

<table>
    <tr>
        <th>Field</th>
        <th>Admin User (Default)</th>
        <th>Regular User (Example)</th>
    </tr>
    <tr>
        <td>Username</td>
        <td><code>admin</code></td>
        <td><code>john_doe</code></td>
    </tr>
    <tr>
        <td>Email</td>
        <td><code>admin@usermgmt.com</code></td>
        <td><code>john@example.com</code></td>
    </tr>
    <tr>
        <td>Password</td>
        <td><code>admin123</code> (plain)<br>$2a$12$... (hashed)</td>
        <td><code>user123</code> (plain)<br>$2a$12$... (hashed)</td>
    </tr>
    <tr>
        <td>Role</td>
        <td><span class="badge badge-danger">ADMIN</span></td>
        <td><span class="badge badge-primary">USER</span></td>
    </tr>
    <tr>
        <td>Created</td>
        <td>Auto-created on app startup</td>
        <td>Created via signup form</td>
    </tr>
</table>

<hr>

<h2>📡 API ENDPOINTS</h2>

<h3>Authentication APIs</h3>

<table>
    <tr>
        <th>Endpoint</th>
        <th>Method</th>
        <th>Auth</th>
        <th>Description</th>
    </tr>
    <tr>
        <td><code>/api/auth/signup</code></td>
        <td class="badge badge-success">POST</td>
        <td>❌ No</td>
        <td>Register new user (auto-assigned USER role)</td>
    </tr>
    <tr>
        <td><code>/api/auth/login</code></td>
        <td class="badge badge-success">POST</td>
        <td>❌ No</td>
        <td>Login and receive JWT token (24h validity)</td>
    </tr>
    <tr>
        <td><code>/api/auth/validate</code></td>
        <td class="badge badge-info">GET</td>
        <td>✅ Yes</td>
        <td>Validate current JWT token</td>
    </tr>
</table>

<h3>User Management APIs</h3>

<table>
    <tr>
        <th>Endpoint</th>
        <th>Method</th>
        <th>Auth</th>
        <th>Role</th>
        <th>Description</th>
    </tr>
    <tr>
        <td><code>/api/users/getAllUsers</code></td>
        <td class="badge badge-info">GET</td>
        <td>✅ Yes</td>
        <td>Any</td>
        <td>Get list of all users</td>
    </tr>
    <tr>
        <td><code>/api/users/getUser</code></td>
        <td class="badge badge-info">GET</td>
        <td>✅ Yes</td>
        <td>Any</td>
        <td>Get user by ID or username</td>
    </tr>
    <tr>
        <td><code>/api/users/updateUser</code></td>
        <td class="badge badge-warning">PUT</td>
        <td>✅ Yes</td>
        <td>Own / ADMIN</td>
        <td>Update user profile</td>
    </tr>
    <tr>
        <td><code>/api/users/deleteUser</code></td>
        <td class="badge badge-danger">DELETE</td>
        <td>✅ Yes</td>
        <td><span class="red">ADMIN only</span></td>
        <td>Delete any user</td>
    </tr>
</table>

<h3>Development Tools</h3>

<table>
    <tr>
        <th>Endpoint</th>
        <th>Description</th>
        <th>Availability</th>
    </tr>
    <tr>
        <td><code>/h2-console</code></td>
        <td>H2 Database web console</td>
        <td>Development only</td>
    </tr>
    <tr>
        <td><code>/swagger-ui.html</code></td>
        <td>Interactive API documentation</td>
        <td>All environments</td>
    </tr>
</table>

<hr style="page-break-after: always;">

<h2>🛡️ SECURITY FEATURES</h2>

<h3>7-Layer Security Architecture</h3>

<table>
    <tr>
        <th>Layer</th>
        <th>Feature</th>
        <th>Protection</th>
    </tr>
    <tr>
        <td>1</td>
        <td><strong>CORS Protection</strong></td>
        <td>Only allows localhost:3000, localhost:5173 (dev origins)</td>
    </tr>
    <tr>
        <td>2</td>
        <td><strong>JWT Authentication</strong></td>
        <td>All APIs (except signup/login) require valid JWT token</td>
    </tr>
    <tr>
        <td>3</td>
        <td><strong>Token Validation</strong></td>
        <td>Signature verification + expiration check (24 hours)</td>
    </tr>
    <tr>
        <td>4</td>
        <td><strong>Password Encryption</strong></td>
        <td>BCrypt hashing with 12 rounds (one-way, irreversible)</td>
    </tr>
    <tr>
        <td>5</td>
        <td><strong>Role Authorization</strong></td>
        <td>@PreAuthorize("hasRole('ADMIN')") for sensitive operations</td>
    </tr>
    <tr>
        <td>6</td>
        <td><strong>Input Validation</strong></td>
        <td>Unique constraints, format checks, SQL injection prevention</td>
    </tr>
    <tr>
        <td>7</td>
        <td><strong>Spring Security Context</strong></td>
        <td>Thread-safe user authentication state management</td>
    </tr>
</table>

<hr>

<h2>👥 WHO CAN DO WHAT?</h2>

<table>
    <tr>
        <th>Action</th>
        <th>Anonymous</th>
        <th>USER</th>
        <th>ADMIN</th>
    </tr>
    <tr>
        <td>Sign Up</td>
        <td class="green">✅ Yes</td>
        <td class="green">✅ Yes</td>
        <td class="green">✅ Yes</td>
    </tr>
    <tr>
        <td>Login</td>
        <td class="green">✅ Yes</td>
        <td class="green">✅ Yes</td>
        <td class="green">✅ Yes</td>
    </tr>
    <tr>
        <td>View All Users</td>
        <td class="red">❌ No</td>
        <td class="green">✅ Yes</td>
        <td class="green">✅ Yes</td>
    </tr>
    <tr>
        <td>View Own Profile</td>
        <td class="red">❌ No</td>
        <td class="green">✅ Yes</td>
        <td class="green">✅ Yes</td>
    </tr>
    <tr>
        <td>Update Own Profile</td>
        <td class="red">❌ No</td>
        <td class="green">✅ Yes</td>
        <td class="green">✅ Yes</td>
    </tr>
    <tr>
        <td>Update Any User</td>
        <td class="red">❌ No</td>
        <td class="red">❌ No</td>
        <td class="green">✅ Yes</td>
    </tr>
    <tr>
        <td>Delete User</td>
        <td class="red">❌ No</td>
        <td class="red">❌ No</td>
        <td class="green">✅ Yes</td>
    </tr>
</table>

<hr>

<h2>⚠️ HTTP STATUS CODES</h2>

<table>
    <tr>
        <th>Code</th>
        <th>Type</th>
        <th>Meaning</th>
        <th>Example</th>
    </tr>
    <tr>
        <td class="green">200</td>
        <td>Success</td>
        <td>OK</td>
        <td>User fetched successfully</td>
    </tr>
    <tr>
        <td class="green">201</td>
        <td>Success</td>
        <td>Created</td>
        <td>User registered successfully</td>
    </tr>
    <tr>
        <td class="red">400</td>
        <td>Client Error</td>
        <td>Bad Request</td>
        <td>Invalid email format, missing fields</td>
    </tr>
    <tr>
        <td class="red">401</td>
        <td>Client Error</td>
        <td>Unauthorized</td>
        <td>Invalid or expired JWT token</td>
    </tr>
    <tr>
        <td class="red">403</td>
        <td>Client Error</td>
        <td>Forbidden</td>
        <td>Non-admin tried to delete user</td>
    </tr>
    <tr>
        <td class="red">404</td>
        <td>Client Error</td>
        <td>Not Found</td>
        <td>User with given ID doesn't exist</td>
    </tr>
    <tr>
        <td class="red">500</td>
        <td>Server Error</td>
        <td>Internal Error</td>
        <td>Database connection failed, bug in code</td>
    </tr>
</table>

<hr style="page-break-after: always;">

<h2>🚀 QUICK START GUIDE</h2>

<h3>Step 1: Start Backend</h3>
<pre>
cd /Users/mac/task1
mvn clean install
mvn spring-boot:run
</pre>

<div class="highlight-box">
    <strong>Look for this in logs:</strong><br>
    <code>====================================<br>
DEFAULT ADMIN USER CREATED:<br>
Username: admin<br>
Password: admin123<br>
====================================</code>
</div>

<h3>Step 2: Start Frontend</h3>
<pre>
cd /Users/mac/user-management-frontend
npm install
npm start
</pre>

<div class="highlight-box">
    <strong>App opens at:</strong> <a href="http://localhost:3000">http://localhost:3000</a>
</div>

<h3>Step 3: Test as Admin</h3>
<table>
    <tr>
        <th>Field</th>
        <th>Value</th>
    </tr>
    <tr>
        <td>Username</td>
        <td><code>admin</code></td>
    </tr>
    <tr>
        <td>Password</td>
        <td><code>admin123</code></td>
    </tr>
    <tr>
        <td>Features</td>
        <td>Can delete users, sees <span class="badge" style="background: #ffc107; color: #000;">⭐ ADMIN</span> badge</td>
    </tr>
</table>

<h3>Step 4: Create Regular User</h3>
<ol style="margin-left: 20px; margin-top: 10px;">
    <li>Click "Sign up here" link</li>
    <li>Fill in all fields (gets USER role automatically)</li>
    <li>Login with new credentials</li>
    <li>Verify delete buttons are NOT visible</li>
</ol>

<hr>

<h2>📊 SYSTEM DATA FLOW</h2>

<pre>
<span class="blue">User Action (React)</span>
    ↓
HTTP Request + <span class="orange">JWT Token</span>
    ↓
<span class="orange">Spring Security Filter</span> (Validate JWT)
    ↓
<span class="blue">Controller</span> (Handle request)
    ↓
<span class="yellow">Service</span> (Business logic + validations)
    ↓
<span class="purple">Repository</span> (Database queries)
    ↓
<span class="purple">H2 Database</span> (Data storage)
    ↓
Response flows back to React
    ↓
<span class="green">UI Updates</span>
</pre>

<hr>

<div class="text-center" style="margin-top: 30px; padding: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); color: white; border-radius: 8px;">
    <h2 style="background: none; color: white; padding: 0; margin: 0 0 15px 0;">🎉 END OF ARCHITECTURE GUIDE</h2>
    <p style="font-size: 14pt; margin: 10px 0;">
        <strong>Default Admin Credentials</strong><br>
        Username: <code style="background: rgba(255,255,255,0.2); color: white;">admin</code> |
        Password: <code style="background: rgba(255,255,255,0.2); color: white;">admin123</code><br>
        Role: <span class="badge" style="background: #ffc107; color: #000;">ADMIN</span>
    </p>
    <p style="font-size: 11pt; margin-top: 15px;">
        Total Pages: ~10 | Created: 2026-01-30
    </p>
</div>

</body>
</html>
"""

# Write the HTML file
with open('SIMPLE_ARCHITECTURE.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("✅ Professional HTML created: SIMPLE_ARCHITECTURE.html")
print("\n📄 To create PDF:")
print("1. Open SIMPLE_ARCHITECTURE.html in your browser (opening now...)")
print("2. Press Cmd+P (Print)")
print("3. Select 'Save as PDF' as destination")
print("4. Save as 'SIMPLE_ARCHITECTURE.pdf'")
print("\nThe HTML will open in your browser now!")
