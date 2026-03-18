from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_fill_color(18, 78, 160)
        self.rect(0, 0, 210, 16, 'F')
        self.set_font('Helvetica', 'B', 10)
        self.set_text_color(255, 255, 255)
        self.set_xy(10, 3)
        self.cell(0, 10, 'Microservices Architecture - Complete Team Guide', ln=False)
        self.set_text_color(0, 0, 0)
        self.ln(16)

    def footer(self):
        self.set_y(-13)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(130, 130, 130)
        self.cell(0, 10, f'Page {self.page_no()}  |  Microservices Complete Guide', align='C')
        self.set_text_color(0, 0, 0)

    def cover_title(self, line1, line2, subtitle):
        self.set_font('Helvetica', 'B', 28)
        self.set_text_color(18, 78, 160)
        self.ln(10)
        self.cell(0, 16, line1, ln=True, align='C')
        self.cell(0, 16, line2, ln=True, align='C')
        self.set_font('Helvetica', '', 13)
        self.set_text_color(90, 90, 90)
        self.cell(0, 10, subtitle, ln=True, align='C')
        self.set_text_color(0, 0, 0)
        self.ln(4)

    def divider(self):
        self.set_draw_color(18, 78, 160)
        self.set_line_width(0.6)
        self.line(10, self.get_y(), 200, self.get_y())
        self.ln(6)

    def chapter_title(self, num, text):
        self.set_font('Helvetica', 'B', 13)
        self.set_text_color(255, 255, 255)
        self.set_fill_color(18, 78, 160)
        self.cell(0, 10, f'  {num}  {text}', ln=True, fill=True)
        self.set_text_color(0, 0, 0)
        self.ln(2)

    def section_title(self, text):
        self.set_font('Helvetica', 'B', 11)
        self.set_text_color(18, 78, 160)
        self.cell(0, 8, text, ln=True)
        self.set_text_color(0, 0, 0)

    def sub_title(self, text):
        self.set_font('Helvetica', 'B', 10)
        self.set_text_color(40, 40, 120)
        self.cell(0, 7, text, ln=True)
        self.set_text_color(0, 0, 0)

    def body(self, text):
        self.set_x(self.l_margin)
        self.set_font('Helvetica', '', 10)
        self.set_text_color(50, 50, 50)
        self.multi_cell(0, 6, text)
        self.set_text_color(0, 0, 0)
        self.ln(2)

    def bullet(self, label, text=''):
        self.set_font('Helvetica', '', 10)
        self.set_text_color(50, 50, 50)
        self.set_x(14)
        if text:
            self.cell(5, 6, chr(183))
            self.set_font('Helvetica', 'B', 10)
            lw = min(self.get_string_width(label + '  '), 58)
            self.cell(lw, 6, label + '  ')
            self.set_font('Helvetica', '', 10)
            self.multi_cell(0, 6, text)
        else:
            self.cell(5, 6, chr(183))
            self.multi_cell(0, 6, label)
        self.set_text_color(0, 0, 0)

    def code_block(self, text):
        self.set_fill_color(240, 244, 248)
        self.set_draw_color(180, 195, 215)
        self.set_font('Courier', '', 8)
        self.set_text_color(25, 25, 60)
        self.multi_cell(0, 5, text, border=1, fill=True)
        self.set_text_color(0, 0, 0)
        self.set_font('Helvetica', '', 10)
        self.ln(2)

    def info_box(self, text, color='blue'):
        self.set_x(self.l_margin)
        if color == 'blue':
            self.set_fill_color(227, 242, 253)
            self.set_draw_color(100, 160, 230)
        elif color == 'green':
            self.set_fill_color(232, 245, 233)
            self.set_draw_color(100, 200, 120)
        elif color == 'orange':
            self.set_fill_color(255, 243, 224)
            self.set_draw_color(230, 160, 80)
        self.set_font('Helvetica', 'I', 9.5)
        self.set_text_color(40, 40, 80)
        self.multi_cell(0, 6, text, border=1, fill=True)
        self.set_text_color(0, 0, 0)
        self.set_font('Helvetica', '', 10)
        self.ln(2)

    def table_header(self, cols):
        self.set_font('Helvetica', 'B', 9)
        self.set_fill_color(18, 78, 160)
        self.set_text_color(255, 255, 255)
        widths = self._col_widths(len(cols))
        for i, col in enumerate(cols):
            self.cell(widths[i], 7, col, border=1, fill=True)
        self.ln()
        self.set_text_color(0, 0, 0)

    def table_row(self, cols, shade=False):
        self.set_font('Helvetica', '', 9)
        if shade:
            self.set_fill_color(245, 248, 252)
        else:
            self.set_fill_color(255, 255, 255)
        self.set_text_color(40, 40, 40)
        widths = self._col_widths(len(cols))
        for i, col in enumerate(cols):
            self.cell(widths[i], 7, col, border=1, fill=True)
        self.ln()
        self.set_text_color(0, 0, 0)

    def _col_widths(self, n):
        total = 190
        if n == 2: return [70, 120]
        if n == 3: return [55, 70, 65]
        if n == 4: return [45, 50, 50, 45]
        return [total // n] * n


# ───────────────────────────────────────────────────────────────
pdf = PDF()
pdf.set_auto_page_break(auto=True, margin=18)
pdf.add_page()

# ═══════════════════════════════════════════════════════════════
# COVER PAGE
# ═══════════════════════════════════════════════════════════════
pdf.cover_title(
    'Microservices Architecture',
    'Complete Team Guide',
    'From Basics to Production Patterns  |  For Developers & Architects'
)
pdf.divider()
pdf.ln(3)

pdf.set_font('Helvetica', 'B', 11)
pdf.set_text_color(18, 78, 160)
pdf.cell(0, 8, 'What You Will Learn:', ln=True)
pdf.set_text_color(0, 0, 0)

topics = [
    ('1.', 'What are Microservices and why they exist'),
    ('2.', 'Monolithic vs Microservices - detailed comparison'),
    ('3.', 'Core design principles (SRP, loose coupling, bounded context)'),
    ('4.', 'Communication - REST, gRPC, and Message Queues'),
    ('5.', 'Service Discovery - how services find each other'),
    ('6.', 'API Gateway - the front door of your system'),
    ('7.', 'Data Consistency - Saga, Outbox, CQRS, Event Sourcing'),
    ('8.', 'Resilience Patterns - Circuit Breaker, Bulkhead, Retry'),
    ('9.', 'Observability - Logs, Metrics, and Distributed Tracing'),
    ('10.', 'Deployment - Docker, Kubernetes, Blue-Green, Canary'),
    ('11.', 'Security in Microservices'),
    ('12.', 'Service Mesh & Sidecar Pattern'),
    ('13.', 'Event-Driven Architecture'),
    ('14.', 'Anti-Patterns and Best Practices'),
]
for num, topic in topics:
    pdf.set_font('Helvetica', '', 10)
    pdf.set_x(14)
    pdf.cell(10, 7, num, ln=False)
    pdf.cell(0, 7, topic, ln=True)

pdf.ln(6)
pdf.info_box(
    'This guide is designed for team members at all levels. Start from Chapter 1 if you are new '
    'to microservices. Jump to specific chapters if you need a deep dive on a particular topic.',
    'blue'
)

# ═══════════════════════════════════════════════════════════════
# CHAPTER 1 - WHAT ARE MICROSERVICES
# ═══════════════════════════════════════════════════════════════
pdf.add_page()
pdf.chapter_title('1.', 'What Are Microservices?')

pdf.body(
    'Microservices is an architectural style where a large application is broken into small, '
    'independent services. Each service is focused on doing ONE thing well, runs in its own '
    'process, and communicates with others over a network.'
)

pdf.section_title('The Simple Analogy')
pdf.body(
    'Think of a restaurant kitchen:\n'
    '  - Monolith  = One cook does everything (takes orders, cooks, plates, cleans)\n'
    '  - Microservices = Specialised stations (grill chef, pastry chef, expeditor, dishwasher)\n\n'
    'Each station is independent. The grill chef can work faster without waiting for the pastry chef. '
    'If the pastry station is slow, the grill keeps running. You can hire more grill chefs on a busy night.'
)

pdf.section_title('Formal Definition')
pdf.info_box(
    '"Microservices are small, autonomous services that work together, each modelling a single '
    'business capability, independently deployable, and communicating over well-defined APIs."',
    'blue'
)

pdf.section_title('A Microservice Must Be:')
rows = [
    ('Property', 'Meaning', 'Example'),
    ('Small', 'Does one thing well', 'Only handles payments'),
    ('Independent', 'Deployed without others', 'Deploy payment alone'),
    ('Autonomous', 'Owns its own data', 'Has its own DB'),
    ('Communicates via API', 'Network calls only', 'REST / gRPC / Events'),
    ('Failure-isolated', 'Crash doesnt spread', 'Orders work if email fails'),
]
pdf.table_header(rows[0])
for i, row in enumerate(rows[1:]):
    pdf.table_row(row, shade=(i % 2 == 0))

pdf.ln(4)
pdf.section_title('Why Were Microservices Created?')
pdf.body('Microservices emerged to solve real problems that grew out of large monolithic applications:')
pdf.bullet('Deployment bottleneck:', 'Changing one line forced the entire app to redeploy')
pdf.bullet('Scaling waste:', 'You had to scale everything even if only one feature was slow')
pdf.bullet('Team friction:', 'Teams blocked each other - everyone touched the same codebase')
pdf.bullet('Technology lock-in:', 'Stuck with one language and framework forever')
pdf.bullet('Long release cycles:', 'Releasing took days/weeks of coordination and testing')

pdf.ln(4)
pdf.info_box(
    'Key Insight: Microservices are NOT a technology - they are an architectural decision. '
    'The same application can be built as a monolith or microservices. The choice depends on your '
    'team size, scale requirements, and domain complexity.',
    'orange'
)

# ═══════════════════════════════════════════════════════════════
# CHAPTER 2 - MONOLITH vs MICROSERVICES
# ═══════════════════════════════════════════════════════════════
pdf.add_page()
pdf.chapter_title('2.', 'Monolithic vs Microservices Architecture')

pdf.section_title('Monolithic Architecture')
pdf.body(
    'Everything lives in ONE codebase, ONE process, ONE database. A single deployable unit '
    'contains all modules: authentication, orders, payments, notifications, etc.'
)
pdf.code_block(
    '+-------------------------------------------------+\n'
    '|           MONOLITHIC APPLICATION                |\n'
    '|                                                 |\n'
    '|  +----------+  +----------+  +-------------+   |\n'
    '|  |   Auth   |  |  Orders  |  |  Payments   |   |\n'
    '|  +----------+  +----------+  +-------------+   |\n'
    '|  +----------+  +----------+  +-------------+   |\n'
    '|  |  Users   |  | Products |  |    Email    |   |\n'
    '|  +----------+  +----------+  +-------------+   |\n'
    '|                                                 |\n'
    '|           Single Shared Database                |\n'
    '+-------------------------------------------------+\n'
    '               Deploy as ONE unit'
)

pdf.section_title('Microservices Architecture')
pdf.body(
    'Each capability is a separate, independently deployable service. Each owns its data '
    'and communicates with others over the network.'
)
pdf.code_block(
    '+------------+    +------------+    +------------+\n'
    '| Auth Svc   |    | Order Svc  |    | Payment Svc|\n'
    '|   DB       |    |   DB       |    |   DB       |\n'
    '+------------+    +------------+    +------------+\n'
    '      |                 |                 |\n'
    '      +------------ API Gateway ----------+\n'
    '                        |\n'
    '               Client Applications'
)

pdf.section_title('Side-by-Side Comparison')
rows = [
    ('Aspect', 'Monolithic', 'Microservices'),
    ('Codebase', 'Single unified', 'Many independent repos'),
    ('Deployment', 'Deploy everything at once', 'Deploy each service alone'),
    ('Scaling', 'Scale whole app', 'Scale only what is needed'),
    ('Database', 'One shared database', 'Each service owns its DB'),
    ('Technology', 'One language/framework', 'Each service can differ'),
    ('Team', 'One large team', 'Small teams per service'),
    ('Failure', 'One bug crashes all', 'Failures isolated per service'),
    ('Communication', 'In-process calls', 'Network calls (REST/gRPC)'),
    ('Complexity', 'Simple to start', 'Complex to operate at scale'),
    ('Testing', 'Test one codebase', 'Test each service + integration'),
    ('Release speed', 'Slow (all must be ready)', 'Fast (independent releases)'),
]
pdf.table_header(rows[0])
for i, row in enumerate(rows[1:]):
    pdf.table_row(row, shade=(i % 2 == 0))

pdf.ln(4)
pdf.section_title('Scaling Differences')
pdf.code_block(
    'Monolith - scale everything even if only Orders is slow:\n'
    '[Full App] [Full App] [Full App]  <- 3 full copies = wasteful\n\n'
    'Microservices - scale only what is slow:\n'
    '[Auth x1]  [Order x5]  [Payment x1]  <- targeted, efficient'
)

pdf.section_title('The Realistic Migration Path')
pdf.body('Most systems start as a monolith and evolve. Never jump straight to microservices on day one.')
pdf.code_block(
    'Phase 1: Monolith       Phase 2: Modular Monolith    Phase 3: Microservices\n'
    '+---------------+       +-----------------------+     +---+  +---+  +---+\n'
    '| Everything    |  -->  | Clear module          | --> | A |  | B |  | C |\n'
    '| tangled       |       | boundaries, 1 deploy  |     +---+  +---+  +---+\n'
    '+---------------+       +-----------------------+\n\n'
    'Amazon, Netflix, Uber - all started as monoliths before migrating to microservices.'
)

pdf.info_box(
    'Rule of thumb: Start with a monolith. Split into microservices ONLY when you feel the '
    'pain of scaling teams, deployments, or infrastructure. Do not do it prematurely.',
    'orange'
)

# ═══════════════════════════════════════════════════════════════
# CHAPTER 3 - CORE PRINCIPLES
# ═══════════════════════════════════════════════════════════════
pdf.add_page()
pdf.chapter_title('3.', 'Core Design Principles')

pdf.section_title('1. Single Responsibility Principle (SRP)')
pdf.body(
    'Each service should do ONE thing and do it well. It should have one reason to change. '
    'If you find yourself saying "this service handles X and Y", it should probably be two services.'
)
pdf.code_block(
    'BAD:  UserService handles users, sends emails, AND processes payments\n\n'
    'GOOD:\n'
    '  UserService    -> manage user profiles only\n'
    '  EmailService   -> send emails only\n'
    '  PaymentService -> process payments only'
)

pdf.section_title('2. Loose Coupling')
pdf.body(
    'Services should know as little as possible about each other. A change in Service A '
    'should NOT require a change in Service B. They communicate through stable APIs or events.'
)
pdf.code_block(
    'Tight Coupling (BAD):\n'
    '  Order Service calls User Service internal database directly\n'
    '  -> Change in User DB schema breaks Order Service\n\n'
    'Loose Coupling (GOOD):\n'
    '  Order Service calls GET /api/users/{id} via HTTP\n'
    '  -> User Service can change its DB without affecting Order Service'
)

pdf.section_title('3. High Cohesion')
pdf.body(
    'Everything within a service should be closely related to that service\'s purpose. '
    'Business logic, data, and operations for one concept should live together.'
)

pdf.section_title('4. Bounded Context (from Domain-Driven Design)')
pdf.body(
    'A bounded context defines the boundary within which a particular model is defined and applicable. '
    'Each microservice typically maps to one bounded context.'
)
pdf.code_block(
    'E-Commerce Domain:\n'
    '+------------------+   +------------------+   +------------------+\n'
    '| Order Context    |   | Catalog Context  |   | Payment Context  |\n'
    '|                  |   |                  |   |                  |\n'
    '| Order, OrderItem |   | Product, Category|   | Payment, Invoice |\n'
    '| Shipping         |   | Price, Stock     |   | Refund           |\n'
    '+------------------+   +------------------+   +------------------+\n'
    '  Order Service            Product Service         Payment Service'
)

pdf.section_title('5. Design for Failure')
pdf.body(
    'In distributed systems, EVERYTHING can fail: network, services, databases. Design every '
    'service assuming its dependencies will fail at some point. Use retries, timeouts, '
    'circuit breakers, and graceful degradation.'
)

pdf.section_title('6. Decentralized Data Management')
pdf.body(
    'Each service owns and manages its own data. No service should reach into another '
    'service\'s database. This is the hardest rule to follow but the most important.'
)
pdf.code_block(
    'WRONG: Order Service reads directly from Users database table\n\n'
    'RIGHT: Order Service calls User Service API to get user data\n'
    '       Order Service stores only what it needs (userId, userName)\n'
    '       This is called data duplication - it is acceptable and expected'
)

pdf.section_title('7. Build for Observability')
pdf.body(
    'You cannot debug what you cannot see. Every service must emit logs, metrics, and traces '
    'from day one. In a system with 50 services, finding a bug without observability is impossible.'
)

pdf.section_title('8. Automate Everything')
pdf.body(
    'With many services, manual deployments and tests become impossible. Invest in CI/CD '
    'pipelines, automated testing, and infrastructure-as-code from the beginning.'
)

pdf.ln(4)
pdf.info_box(
    'The 12-Factor App methodology (12factor.net) defines best practices for building microservices: '
    'store config in environment, stateless processes, disposable services, dev/prod parity, and more.',
    'blue'
)

# ═══════════════════════════════════════════════════════════════
# CHAPTER 4 - COMMUNICATION
# ═══════════════════════════════════════════════════════════════
pdf.add_page()
pdf.chapter_title('4.', 'Communication Between Services')

pdf.body(
    'Services are separate processes, so they must communicate over a network. '
    'There are three main approaches:'
)

pdf.section_title('4.1  HTTP / REST')
pdf.body(
    'Services communicate over standard HTTP using REST conventions. One service calls another\'s '
    'API and waits for a response. This is synchronous - the caller blocks until it gets a reply.'
)
pdf.code_block(
    'Order Service  ----> HTTP GET /users/42 ----->  User Service\n'
    '               <---- 200 OK { "id": 42 } <----\n\n'
    'Request methods:\n'
    '  GET    -> Read data\n'
    '  POST   -> Create data\n'
    '  PUT    -> Update data\n'
    '  DELETE -> Remove data\n\n'
    'Response codes:\n'
    '  200 OK          -> Success\n'
    '  201 Created     -> Resource created\n'
    '  400 Bad Request -> Client error\n'
    '  401 Unauthorized-> Auth required\n'
    '  404 Not Found   -> Resource missing\n'
    '  500 Server Error-> Internal failure'
)
pdf.bullet('Best for:', 'Public-facing APIs, simple request-response, CRUD operations')
pdf.bullet('Drawback:', 'Both services must be running at the same time (temporal coupling)')
pdf.ln(3)

pdf.section_title('4.2  gRPC (Remote Procedure Call)')
pdf.body(
    'A high-performance framework by Google. Services call each other like local method calls but '
    'over the network. Uses binary encoding (Protocol Buffers) instead of JSON - much faster.'
)
pdf.code_block(
    '// Define contract in a .proto file\n'
    'service UserService {\n'
    '  rpc GetUser (UserRequest) returns (UserResponse);\n'
    '  rpc ListUsers (Empty) returns (stream UserResponse); // streaming!\n'
    '}\n\n'
    'message UserRequest { int64 id = 1; }\n'
    'message UserResponse { int64 id = 1; string name = 2; string email = 3; }\n\n'
    '// Code is generated automatically for Java, Go, Python, etc.\n'
    '// Services call it like a local method:\n'
    'UserResponse user = stub.getUser(UserRequest.newBuilder().setId(42).build());'
)

rows = [
    ('Feature', 'REST/HTTP', 'gRPC'),
    ('Protocol', 'HTTP/1.1', 'HTTP/2'),
    ('Format', 'JSON (text)', 'Protobuf (binary)'),
    ('Speed', 'Medium', 'Fast (5-10x smaller)'),
    ('Streaming', 'No', 'Yes (bidirectional)'),
    ('Type safety', 'No', 'Yes (generated code)'),
    ('Browser support', 'Full', 'Limited (needs proxy)'),
    ('Best for', 'External/public APIs', 'Internal high-perf calls'),
]
pdf.table_header(rows[0])
for i, row in enumerate(rows[1:]):
    pdf.table_row(row, shade=(i % 2 == 0))
pdf.ln(4)

pdf.section_title('4.3  Message Queues (Asynchronous)')
pdf.body(
    'Services communicate by publishing messages to a shared broker (e.g. Kafka, RabbitMQ). '
    'The sender does NOT wait for a response - it fires and forgets. This is asynchronous.'
)
pdf.code_block(
    'Order Service ---> [Queue: order.placed] ---> Email Service\n'
    '  (publishes,                             ---> Inventory Service\n'
    '   continues)                             ---> Analytics Service\n\n'
    'Patterns:\n'
    '  Point-to-Point: 1 producer  -> 1 consumer   (job queue)\n'
    '  Pub/Sub:        1 producer  -> N consumers   (event broadcast)\n\n'
    'Message Broker tools: Apache Kafka, RabbitMQ, AWS SQS/SNS, NATS'
)
pdf.bullet('Best for:', 'Events, background jobs, fan-out notifications, high volume data')
pdf.bullet('Drawback:', 'Eventual consistency - system takes time to reach final state')
pdf.ln(3)

pdf.section_title('Synchronous vs Asynchronous Summary')
pdf.code_block(
    'SYNCHRONOUS (REST / gRPC):\n'
    '  Service A ---request---> Service B\n'
    '  Service A <---response-- Service B\n'
    '  A waits. Both must be up. Immediate result.\n\n'
    'ASYNCHRONOUS (Message Queue):\n'
    '  Service A ---event---> [Broker] ---event---> Service B\n'
    '  A does not wait. B can be down temporarily. Result comes later.'
)

pdf.section_title('How They Work Together in Practice')
pdf.code_block(
    'Mobile App\n'
    '    |\n'
    '    | HTTP/REST (public API)\n'
    '    v\n'
    'API Gateway\n'
    '    |\n'
    '    +-- gRPC ----------> User Service     (fast internal call)\n'
    '    |\n'
    '    +-- gRPC ----------> Product Service  (fast internal call)\n'
    '    |\n'
    '    +-- publishes to --> [Message Queue]\n'
    '                              |\n'
    '                         +----+----+\n'
    '                         |         |\n'
    '                    Email Svc   Analytics Svc  (async background work)'
)

# ═══════════════════════════════════════════════════════════════
# CHAPTER 5 - SERVICE DISCOVERY
# ═══════════════════════════════════════════════════════════════
pdf.add_page()
pdf.chapter_title('5.', 'Service Discovery')

pdf.section_title('The Problem')
pdf.body(
    'In a dynamic cloud environment, services start, stop, crash, and restart constantly. '
    'IP addresses change every time a container restarts. You cannot hardcode "User Service is at 192.168.1.5". '
    'You need a system that always knows where every service is.'
)
pdf.code_block(
    'User Service was at  192.168.1.10:8080  (crashed, restarted)\n'
    '              now at  192.168.1.47:8081  (new container)\n'
    '              soon at  10.0.2.15:8080   (scaled to new host)\n\n'
    'Solution: Service Registry - the phonebook of your system'
)

pdf.section_title('Service Registry')
pdf.body('A central database mapping service name to its current network address.')
pdf.code_block(
    '+--------------------------------------------+\n'
    '|           SERVICE REGISTRY                 |\n'
    '|                                            |\n'
    '|  Service Name    | Host        | Port      |\n'
    '|  ----------------+-------------+---------  |\n'
    '|  user-service    | 10.0.1.5    | 8080      |\n'
    '|  user-service    | 10.0.1.6    | 8080      |  <- 2 instances\n'
    '|  order-service   | 10.0.2.10   | 9090      |\n'
    '|  payment-service | 10.0.3.15   | 7070      |\n'
    '+--------------------------------------------+\n'
    'Tools: Netflix Eureka, HashiCorp Consul, etcd, Zookeeper'
)

pdf.section_title('How Registration Works - Heartbeat')
pdf.code_block(
    'Service starts\n'
    '  --> Registers: { name: user-service, host: 10.0.1.5, port: 8080 }\n'
    '  --> Sends heartbeat every 10 seconds\n'
    '  --> Registry marks it HEALTHY\n\n'
    'Service crashes\n'
    '  --> Heartbeat stops\n'
    '  --> Registry removes it after timeout\n'
    '  --> Future lookups only return healthy instances'
)

pdf.section_title('Client-Side Discovery')
pdf.body('The calling service queries the registry and picks which instance to call.')
pdf.code_block(
    'Order Service                          User Service\n'
    '     |                                      |\n'
    '     |  1. Query registry: where is         |\n'
    '     |     "user-service"?                  |\n'
    '     +---------> Registry                   |\n'
    '     |           returns:                   |\n'
    '     |           [10.0.1.5:8080,            |\n'
    '     |            10.0.1.6:8080]            |\n'
    '     |                                      |\n'
    '     |  2. Pick one (load balance)          |\n'
    '     |  3. Call directly                    |\n'
    '     +------------------------------------->\n'
    '\n'
    'Tools: Netflix Ribbon + Eureka'
)

pdf.section_title('Server-Side Discovery')
pdf.body('A load balancer or router handles the registry lookup. The calling service knows nothing about discovery.')
pdf.code_block(
    'Order Service                     Load Balancer\n'
    '     |                                  |\n'
    '     |  1. Call "user-service"          |\n'
    '     +--------------------------------->|\n'
    '                                        |  2. Query registry\n'
    '                                        |  3. Pick instance\n'
    '                                        |  4. Forward request\n'
    '                                        +--> User Service (any instance)\n'
    '\n'
    'Tools: AWS ALB, Kubernetes Services, NGINX'
)

pdf.section_title('Kubernetes Built-In DNS Discovery')
pdf.body('Kubernetes has service discovery built in. No registry code needed in your service.')
pdf.code_block(
    '# Define a Service object in Kubernetes\n'
    'apiVersion: v1\n'
    'kind: Service\n'
    'metadata:\n'
    '  name: user-service\n'
    'spec:\n'
    '  selector:\n'
    '    app: user-service\n'
    '  ports:\n'
    '    - port: 8080\n\n'
    '# Any pod can now call:\n'
    'http://user-service:8080/users/42\n'
    '# Kubernetes DNS resolves this automatically'
)

# ═══════════════════════════════════════════════════════════════
# CHAPTER 6 - API GATEWAY
# ═══════════════════════════════════════════════════════════════
pdf.add_page()
pdf.chapter_title('6.', 'API Gateway')

pdf.body(
    'The API Gateway is the single entry point for all clients. Instead of clients knowing '
    'about 20 different services and their addresses, they only talk to the gateway.'
)

pdf.code_block(
    '                      CLIENTS\n'
    '       +----------+-----------+----------+\n'
    '     Mobile      Web App   3rd Party    IoT\n'
    '       +----------+-----------+----------+\n'
    '                       |\n'
    '              +--------v--------+\n'
    '              |   API GATEWAY   |\n'
    '              |                 |\n'
    '              | * Authentication|\n'
    '              | * Rate Limiting |\n'
    '              | * Routing       |\n'
    '              | * Logging       |\n'
    '              | * SSL           |\n'
    '              +--------+--------+\n'
    '                       |\n'
    '      +----------------+----------------+\n'
    '      v                v                v\n'
    '  User Svc        Order Svc        Payment Svc'
)

pdf.section_title('What the API Gateway Does')
rows = [
    ('Responsibility', 'Description'),
    ('Routing', 'Forwards /users/* to User Service, /orders/* to Order Service'),
    ('Authentication', 'Validates JWT before requests reach any service'),
    ('Rate Limiting', 'Blocks clients making too many requests'),
    ('SSL Termination', 'Handles HTTPS so internal services use plain HTTP'),
    ('Load Balancing', 'Distributes requests across service instances'),
    ('Request Aggregation', 'Combines multiple service calls into one response'),
    ('Caching', 'Returns cached responses without hitting services'),
    ('Logging', 'Central place to log all requests and responses'),
]
pdf.table_header(rows[0])
for i, row in enumerate(rows[1:]):
    pdf.table_row(row, shade=(i % 2 == 0))

pdf.ln(4)
pdf.section_title('Request Aggregation Example')
pdf.body(
    'Without gateway: Mobile app makes 3 separate calls.\n'
    'With gateway: App makes 1 call. Gateway fetches from 3 services and combines.'
)
pdf.code_block(
    'Mobile App                    API Gateway\n'
    '    |                             |\n'
    '    |  GET /dashboard             |\n'
    '    +---------------------------> |  -> GET /users/me       -> User Service\n'
    '                                  |  -> GET /orders/recent  -> Order Service\n'
    '                                  |  -> GET /notifications  -> Notif. Service\n'
    '    <--------------------------- +\n'
    '    { user: {...},                |  Combined into one response\n'
    '      orders: [...],             |\n'
    '      notifications: [...] }     |'
)

pdf.section_title('Popular API Gateway Tools')
pdf.bullet('Kong:', 'Open source, plugin-based, Lua/Go plugins')
pdf.bullet('AWS API Gateway:', 'Fully managed, integrates with Lambda and ECS')
pdf.bullet('NGINX:', 'High performance, widely used reverse proxy')
pdf.bullet('Traefik:', 'Cloud-native, auto-discovers services in Docker/K8s')
pdf.bullet('Spring Cloud Gateway:', 'Java-based, integrates with Spring Boot ecosystem')

# ═══════════════════════════════════════════════════════════════
# CHAPTER 7 - DATA CONSISTENCY
# ═══════════════════════════════════════════════════════════════
pdf.add_page()
pdf.chapter_title('7.', 'Data Consistency in Microservices')

pdf.section_title('The Core Problem')
pdf.body(
    'In a monolith, you use a single database transaction. Either all changes happen, or none do. '
    'In microservices, each service has its own database. You CANNOT do a distributed transaction easily.'
)
pdf.code_block(
    '-- Monolith: This works perfectly\n'
    'BEGIN TRANSACTION;\n'
    '  UPDATE accounts SET balance = balance - 100 WHERE id = 1;\n'
    '  UPDATE accounts SET balance = balance + 100 WHERE id = 2;\n'
    'COMMIT;  -- both happen or neither happen\n\n'
    '-- Microservices: Each service has its own DB\n'
    'Order Service (MySQL)   +   Payment Service (Postgres)   +   Inventory (MongoDB)\n'
    '  No shared transaction possible!'
)

pdf.info_box(
    'CAP Theorem: A distributed system can only guarantee 2 of: Consistency, Availability, '
    'Partition Tolerance. Microservices typically choose Availability + Partition Tolerance, '
    'accepting eventual consistency.',
    'orange'
)

pdf.section_title('Pattern 1: Saga Pattern')
pdf.body(
    'A Saga breaks a distributed transaction into a sequence of local transactions. '
    'Each step publishes an event. If one step fails, compensating transactions undo previous steps.'
)
pdf.code_block(
    'Order Service       Payment Service      Inventory Service\n'
    '     |                   |                     |\n'
    '     | 1. CreateOrder     |                     |\n'
    '     |    Publish:        |                     |\n'
    '     |    OrderCreated -> |                     |\n'
    '     |                   | 2. ChargePayment     |\n'
    '     |                   |    Publish:          |\n'
    '     |                   |    PaymentDone ----> |\n'
    '     |                   |                     | 3. Reserve Stock\n'
    '     |                   |                     |    Publish: Done\n'
    '     | 4. Confirm Order  |                     |\n\n'
    '-- On failure: Compensating transactions run in reverse --\n'
    '  StockFailed -> RefundPayment -> CancelOrder'
)

pdf.section_title('Pattern 2: Outbox Pattern')
pdf.body(
    'Solves the dual-write problem: ensures a DB write and an event publish always happen together.'
)
pdf.code_block(
    'PROBLEM:\n'
    '  1. Save order to DB    OK\n'
    '  2. Publish event       FAIL (broker crashed)\n'
    '  Result: Order exists but nobody knows\n\n'
    'SOLUTION - Write to outbox table in same transaction:\n'
    '  BEGIN;\n'
    '    INSERT INTO orders (id, status) VALUES (1, "created");\n'
    '    INSERT INTO outbox (event, payload, sent)\n'
    '      VALUES ("OrderCreated", {...}, false);\n'
    '  COMMIT;\n\n'
    '  A relay process polls outbox -> publishes to broker -> marks sent=true\n'
    '  Guarantee: both DB write and event always happen together'
)

pdf.section_title('Pattern 3: CQRS (Command Query Responsibility Segregation)')
pdf.body(
    'Separate the write model (commands: create, update, delete) from '
    'the read model (queries: search, list, get).'
)
pdf.code_block(
    'WRITE SIDE:\n'
    '  Client -> Command -> Order Service -> Orders DB (normalised, source of truth)\n'
    '                           | publishes event\n'
    '                      Message Bus\n'
    '                           |\n'
    'READ SIDE (optimised for queries):\n'
    '  -> Order View DB  (denormalised, fast lookups)\n'
    '  -> Dashboard DB   (aggregated stats)\n'
    '  -> Search Index   (full text search)\n\n'
    'Client reads from READ side. Client writes to WRITE side. They evolve independently.'
)

pdf.section_title('Pattern 4: Event Sourcing')
pdf.body(
    'Instead of storing current state, store the FULL HISTORY of events. '
    'Replay events to rebuild current state at any point in time.'
)
pdf.code_block(
    'Traditional:                    Event Sourcing:\n'
    '+------------------+            +-----------------------------------+\n'
    '| orders           |            | order_events                      |\n'
    '| id: 1            |            | 1. OrderCreated  { amount: 100 }  |\n'
    '| status: shipped  |            | 2. PaymentCharged{ amount: 100 }  |\n'
    '| amount: 100      |            | 3. ItemShipped   { trackId: X  }  |\n'
    '+------------------+            +-----------------------------------+\n'
    '                                Replay -> builds current state\n'
    '                                Full audit trail built in'
)

# ═══════════════════════════════════════════════════════════════
# CHAPTER 8 - RESILIENCE PATTERNS
# ═══════════════════════════════════════════════════════════════
pdf.add_page()
pdf.chapter_title('8.', 'Resilience Patterns')

pdf.body(
    'In distributed systems, failures are inevitable. Resilience patterns prevent one failing '
    'service from taking down the entire system.'
)

pdf.section_title('Circuit Breaker')
pdf.body(
    'Named after electrical circuit breakers. When a service is failing, the circuit "trips" '
    'and stops sending requests to it, allowing it time to recover.'
)
pdf.code_block(
    'CLOSED (normal):          OPEN (tripped):          HALF-OPEN (testing):\n'
    '+------------------+      +------------------+      +------------------+\n'
    '| Requests flow    |      | All requests     |      | Let a few test   |\n'
    '| freely           |      | fail immediately |      | requests through |\n'
    '| Normal operation |      | No calls to      |      |                  |\n'
    '+------------------+      | failing service  |      +------------------+\n'
    '   Too many failures ->   +------------------+      Success -> CLOSED\n'
    '                          After timeout ->           Failure -> OPEN\n\n'
    'Example threshold: 5 failures in 10 seconds -> circuit opens\n'
    'Tools: Resilience4j (Java), Hystrix (Netflix), Polly (.NET)'
)

pdf.section_title('Retry Pattern')
pdf.body(
    'Automatically retry a failed request. Network glitches are temporary - a retry often succeeds.'
)
pdf.code_block(
    'Attempt 1 --> FAIL (network blip)\n'
    '  wait 1 second\n'
    'Attempt 2 --> FAIL\n'
    '  wait 2 seconds  (exponential backoff)\n'
    'Attempt 3 --> SUCCESS\n\n'
    'Exponential Backoff: wait time doubles each retry\n'
    'Jitter: add random delay to prevent thundering herd\n'
    'Max retries: set a limit (e.g. 3 retries) to avoid infinite loops'
)

pdf.section_title('Bulkhead Pattern')
pdf.body(
    'Isolates resources so one failing service cannot consume everything. '
    'Named after ship bulkheads that prevent one leak from sinking the whole ship.'
)
pdf.code_block(
    'WITHOUT Bulkhead:                 WITH Bulkhead:\n'
    '+---------------------+           +-----------+----------+\n'
    '|   Thread Pool (20)  |           | Pool A    | Pool B   |\n'
    '|                     |           | (10)      | (10)     |\n'
    '| Service A uses all  |           |           |          |\n'
    '| 20 threads          |           | Service A | Service B|\n'
    '| Service B gets none |           | crashes   | still    |\n'
    '| Service B fails too |           | pool only | works    |\n'
    '+---------------------+           +-----------+----------+'
)

pdf.section_title('Timeout Pattern')
pdf.body(
    'Always set a maximum time to wait for a response. Without timeouts, '
    'a slow service holds threads forever, exhausting resources.'
)
pdf.code_block(
    'NO timeout:\n'
    '  Order Service calls User Service\n'
    '  User Service is slow...\n'
    '  Order thread is blocked for 30 seconds\n'
    '  100 concurrent requests = 100 blocked threads = system hangs\n\n'
    'WITH timeout:\n'
    '  Order Service calls User Service\n'
    '  After 2 seconds: TimeoutException thrown\n'
    '  Thread is freed. Order Service returns error gracefully.'
)

pdf.section_title('Rate Limiting')
pdf.body('Controls how many requests a client can make in a time window. Prevents abuse and protects services.')
pdf.code_block(
    'Client A --> 100 req/min --> ALLOWED\n'
    'Client B --> 500 req/min --> BLOCKED (429 Too Many Requests)\n\n'
    'Algorithms:\n'
    '  Token Bucket:  Bucket refills at N tokens/sec. Each request costs 1 token.\n'
    '  Fixed Window:  Count resets every minute.\n'
    '  Sliding Window: Moving time window, smoother rate control.'
)

pdf.section_title('Idempotency')
pdf.body(
    'The same operation called multiple times produces the same result. '
    'Critical because retries are common in microservices.'
)
pdf.code_block(
    'WITHOUT idempotency:\n'
    '  POST /charge $100 -> charges $100\n'
    '  POST /charge $100 -> charges $100 AGAIN (double charge!)\n\n'
    'WITH idempotency key:\n'
    '  POST /charge { idempotencyKey: "abc-123", amount: 100 } -> charges $100\n'
    '  POST /charge { idempotencyKey: "abc-123", amount: 100 } -> returns same\n'
    '                                                            result, no charge\n'
    'Server stores processed keys with their responses.'
)

# ═══════════════════════════════════════════════════════════════
# CHAPTER 9 - OBSERVABILITY
# ═══════════════════════════════════════════════════════════════
pdf.add_page()
pdf.chapter_title('9.', 'Observability - Logs, Metrics & Traces')

pdf.body(
    'You cannot debug a distributed system without observability. With 50 services, '
    'a single user request may touch 10 of them. You must be able to see what happened.'
)

pdf.section_title('The Three Pillars of Observability')
pdf.code_block(
    '+------------------+  +------------------+  +--------------------+\n'
    '|      LOGS        |  |     METRICS      |  |      TRACES        |\n'
    '|                  |  |                  |  |                    |\n'
    '| What happened    |  | How much / fast  |  | How a request      |\n'
    '|                  |  |                  |  | travelled          |\n'
    '| "Payment failed  |  | 500 req/sec      |  | A -> B -> C -> D   |\n'
    '|  for user 42 at  |  | 99ms latency p99 |  | took 120ms total   |\n'
    '|  14:32:05"       |  | 0.1% error rate  |  | failed at C        |\n'
    '+------------------+  +------------------+  +--------------------+\n'
    '  ELK / Splunk          Prometheus/Grafana    Jaeger / Zipkin'
)

pdf.section_title('1. Logging')
pdf.body('Logs are timestamped records of events. In microservices, all logs should be structured (JSON).')
pdf.code_block(
    '// Bad log (unstructured):\n'
    '"Payment failed for user 42"\n\n'
    '// Good log (structured JSON):\n'
    '{\n'
    '  "timestamp": "2024-01-15T14:32:05Z",\n'
    '  "level": "ERROR",\n'
    '  "service": "payment-service",\n'
    '  "traceId": "abc-123",\n'
    '  "userId": 42,\n'
    '  "event": "payment_failed",\n'
    '  "reason": "insufficient_funds",\n'
    '  "amount": 100.00\n'
    '}\n\n'
    'Centralise logs: ELK Stack (Elasticsearch + Logstash + Kibana), Splunk, Datadog'
)

pdf.section_title('2. Metrics')
pdf.body('Metrics are numerical measurements collected over time. They tell you the health of your system.')
pdf.code_block(
    'Key metrics to track:\n\n'
    'RED Method (for services):\n'
    '  Rate:    requests per second\n'
    '  Errors:  error rate percentage\n'
    '  Duration: latency (p50, p95, p99)\n\n'
    'USE Method (for infrastructure):\n'
    '  Utilisation: CPU/Memory usage %\n'
    '  Saturation:  queue depth, thread pool usage\n'
    '  Errors:      error count\n\n'
    'Tools: Prometheus (collect) + Grafana (visualise dashboards)'
)

pdf.section_title('3. Distributed Tracing')
pdf.body(
    'Tracks a single request as it flows through multiple services. '
    'Each service adds a span to the trace, recording its contribution to the total time.'
)
pdf.code_block(
    'User request  --> Trace ID: abc-123\n'
    '\n'
    'API Gateway    [Span 1:  5ms]\n'
    '  |\n'
    'Order Service  [Span 2: 20ms]\n'
    '  |\n'
    '  +-- User Service    [Span 3: 10ms]\n'
    '  |     |\n'
    '  |   User DB         [Span 4:  5ms]\n'
    '  |\n'
    '  +-- Payment Service [Span 5: 50ms]  <-- SLOW! bottleneck here\n'
    '        |\n'
    '      Payment DB      [Span 6: 30ms]\n'
    '\n'
    'Total: 120ms  --> Payment Service + DB = 80ms of that!\n'
    'Tools: Jaeger, Zipkin, AWS X-Ray, Datadog APM'
)

pdf.section_title('How Trace ID Propagates')
pdf.code_block(
    'API Gateway receives request\n'
    '  -> generates Trace ID: "abc-123"\n'
    '  -> passes it as HTTP header: X-Trace-Id: abc-123\n\n'
    'Order Service receives request\n'
    '  -> reads X-Trace-Id: abc-123\n'
    '  -> logs with traceId: abc-123\n'
    '  -> passes it when calling User Service\n\n'
    'All services log with the same traceId\n'
    '-> Search traceId in log aggregator\n'
    '-> See complete journey of that one request'
)

# ═══════════════════════════════════════════════════════════════
# CHAPTER 10 - DEPLOYMENT
# ═══════════════════════════════════════════════════════════════
pdf.add_page()
pdf.chapter_title('10.', 'Deployment - Docker, Kubernetes & Strategies')

pdf.section_title('10.1  Docker (Containerisation)')
pdf.body(
    'Docker packages a service and ALL its dependencies into a portable container. '
    '"Works on my machine" becomes "works everywhere".'
)
pdf.code_block(
    '+------------------------------------------+\n'
    '|            DOCKER CONTAINER              |\n'
    '|                                          |\n'
    '|  Your App Code (Order Service)           |\n'
    '|  + Runtime (JVM 17)                      |\n'
    '|  + Libraries (Spring Boot, Jackson)      |\n'
    '|  + Config (application.properties)       |\n'
    '+------------------------------------------+\n'
    '  Same container runs on Dev / CI / Staging / Production\n\n'
    '# Dockerfile for a Spring Boot service:\n'
    'FROM eclipse-temurin:17-jre\n'
    'COPY target/order-service.jar app.jar\n'
    'EXPOSE 8080\n'
    'ENTRYPOINT ["java", "-jar", "/app.jar"]\n\n'
    '# Build and run:\n'
    'docker build -t order-service:1.0 .\n'
    'docker run -p 8080:8080 order-service:1.0'
)

pdf.section_title('Docker Compose - Run Multiple Services Locally')
pdf.code_block(
    '# docker-compose.yml\n'
    'version: "3"\n'
    'services:\n'
    '  user-service:\n'
    '    image: user-service:1.0\n'
    '    ports: ["8081:8080"]\n\n'
    '  order-service:\n'
    '    image: order-service:1.0\n'
    '    ports: ["8082:8080"]\n\n'
    '  payment-service:\n'
    '    image: payment-service:1.0\n'
    '    ports: ["8083:8080"]\n\n'
    '# Start all services:\n'
    'docker-compose up'
)

pdf.section_title('10.2  Kubernetes (Orchestration)')
pdf.body(
    'Kubernetes (K8s) manages thousands of containers. It starts them, restarts crashed ones, '
    'scales them, routes traffic, and handles rolling updates.'
)
pdf.code_block(
    'KUBERNETES CLUSTER\n'
    '+----------------------------------------------------+\n'
    '|  Node 1              Node 2            Node 3      |\n'
    '|  +----------------+  +------------+  +----------+  |\n'
    '|  | user-pod       |  | order-pod  |  | pay-pod  |  |\n'
    '|  | user-pod       |  | pay-pod    |  | user-pod |  |\n'
    '|  | order-pod      |  |            |  |          |  |\n'
    '|  +----------------+  +------------+  +----------+  |\n'
    '|                                                    |\n'
    '|  Kubernetes handles:                               |\n'
    '|  * Schedule pods on nodes                         |\n'
    '|  * Restart crashed pods automatically             |\n'
    '|  * Scale pods up/down based on CPU/memory         |\n'
    '|  * Rolling updates with zero downtime             |\n'
    '+----------------------------------------------------+'
)

pdf.section_title('10.3  Deployment Strategies')

pdf.sub_title('Blue-Green Deployment')
pdf.body('Two identical environments. Switch traffic instantly. Zero downtime. Easy rollback.')
pdf.code_block(
    'Load Balancer\n'
    '     |\n'
    '     +---> BLUE (v1) LIVE  <- 100% traffic\n'
    '     +---> GREEN (v2) IDLE <- being tested\n\n'
    'After GREEN passes tests:\n'
    '     +---> BLUE (v1) IDLE  <- kept for rollback\n'
    '     +---> GREEN (v2) LIVE <- 100% traffic'
)

pdf.sub_title('Canary Release')
pdf.body('Gradually shift traffic to new version. Monitor error rates. Rollback instantly if issues appear.')
pdf.code_block(
    'Week 1: v1 100%  v2   0%   (just deploy v2)\n'
    'Week 2: v1  80%  v2  20%   (monitor errors)\n'
    'Week 3: v1  50%  v2  50%   (still good)\n'
    'Week 4: v1   0%  v2 100%   (full rollout)\n\n'
    'If v2 shows errors at any stage -> rollback to v1 immediately'
)

pdf.sub_title('Rolling Deployment')
pdf.body('Replace old instances one by one. Always some instances up.')
pdf.code_block(
    'Start:   [v1] [v1] [v1] [v1]\n'
    'Step 1:  [v2] [v1] [v1] [v1]\n'
    'Step 2:  [v2] [v2] [v1] [v1]\n'
    'Step 3:  [v2] [v2] [v2] [v1]\n'
    'Done:    [v2] [v2] [v2] [v2]'
)

# ═══════════════════════════════════════════════════════════════
# CHAPTER 11 - SECURITY
# ═══════════════════════════════════════════════════════════════
pdf.add_page()
pdf.chapter_title('11.', 'Security in Microservices')

pdf.section_title('JWT (JSON Web Token)')
pdf.body(
    'The most common approach for authenticating users across services. '
    'A signed token that proves identity without calling Auth Service every time.'
)
pdf.code_block(
    'JWT Structure (3 parts separated by dots):\n'
    '  eyJhbGciOiJIUzI1NiJ9.eyJ1c2VySWQiOjQyfQ.signature\n'
    '  [   Header (base64)  ][  Payload (base64) ][ Signature ]\n\n'
    'Header:  { "alg": "HS256", "typ": "JWT" }\n'
    'Payload: { "userId": 42, "role": "ADMIN", "exp": 1714000000 }\n'
    'Signature: HMAC(header + payload, secretKey)\n\n'
    'JWT Flow:\n'
    '1. User logs in  --> Auth Service validates password\n'
    '2. Auth Service  --> signs JWT with secret key, returns to client\n'
    '3. Client stores token in localStorage / cookie\n'
    '4. Every request --> sends: Authorization: Bearer <token>\n'
    '5. Each service  --> verifies signature locally (no auth service call)\n'
    '6. Expired token --> 401 Unauthorized'
)

pdf.section_title('Mutual TLS (mTLS)')
pdf.body(
    'For service-to-service communication, both sides prove their identity using certificates. '
    'Prevents rogue services from making requests.'
)
pdf.code_block(
    'Normal TLS:  Client trusts Server certificate\n'
    'mTLS:        Client trusts Server AND Server trusts Client\n\n'
    'Order Service --> proves identity with its cert --> Payment Service\n'
    'Payment Service --> proves identity with its cert --> Order Service\n\n'
    'A hacker cannot fake Order Service without its private certificate key\n'
    'Service Meshes (Istio, Linkerd) handle mTLS automatically'
)

pdf.section_title('OAuth 2.0 / OpenID Connect')
pdf.body(
    'Standard protocols for delegated authorization. Used when third-party applications '
    'need access to your services (e.g. "Login with Google").'
)
pdf.code_block(
    'Roles:\n'
    '  Resource Owner:   The user\n'
    '  Client:           The app requesting access\n'
    '  Auth Server:      Issues tokens (Keycloak, Auth0, Okta)\n'
    '  Resource Server:  Your microservice\n\n'
    'Flow:\n'
    '  User --> App requests access --> Auth Server\n'
    '  User logs in at Auth Server --> gets Authorization Code\n'
    '  App exchanges code for Access Token\n'
    '  App calls microservice with token\n'
    '  Microservice validates token with Auth Server'
)

pdf.section_title('Security Best Practices')
rows = [
    ('Practice', 'Why It Matters'),
    ('Validate JWT at API Gateway', 'Single enforcement point, services trust gateway'),
    ('Use HTTPS everywhere', 'Encrypt data in transit'),
    ('Least privilege principle', 'Services only have permissions they need'),
    ('Secrets management (Vault)', 'Never hardcode passwords, DB credentials'),
    ('Rate limiting at gateway', 'Prevent brute force and DDoS'),
    ('Input validation', 'Prevent SQL injection, XSS at every service'),
    ('Audit logging', 'Track who did what and when'),
    ('Rotate credentials regularly', 'Limit blast radius if credentials leak'),
]
pdf.table_header(rows[0])
for i, row in enumerate(rows[1:]):
    pdf.table_row(row, shade=(i % 2 == 0))

# ═══════════════════════════════════════════════════════════════
# CHAPTER 12 - SERVICE MESH & SIDECAR
# ═══════════════════════════════════════════════════════════════
pdf.add_page()
pdf.chapter_title('12.', 'Service Mesh & Sidecar Pattern')

pdf.section_title('The Sidecar Pattern')
pdf.body(
    'A sidecar is a helper process deployed alongside every service instance. '
    'It handles cross-cutting concerns so your service code stays focused on business logic.'
)
pdf.code_block(
    '+-------------------------------------------+\n'
    '|             SERVICE POD / CONTAINER        |\n'
    '|                                           |\n'
    '|  +------------------+  +---------------+  |\n'
    '|  |   Your Service   |  |   Sidecar     |  |\n'
    '|  |  (business logic)|  |               |  |\n'
    '|  |                  |  | * Logging     |  |\n'
    '|  |  No network code |  | * Metrics     |  |\n'
    '|  |  No TLS code     |  | * TLS/mTLS    |  |\n'
    '|  |  No retry code   |  | * Retries     |  |\n'
    '|  |                  |  | * Tracing     |  |\n'
    '|  +------------------+  +---------------+  |\n'
    '|         |                      |          |\n'
    '|         +-- shared localhost --+          |\n'
    '+-------------------------------------------+\n'
    '  Most popular sidecar: Envoy Proxy'
)

pdf.section_title('Service Mesh')
pdf.body(
    'When every service has a sidecar, the collection of sidecars forms a mesh. '
    'A control plane manages and configures all sidecars centrally.'
)
pdf.code_block(
    '+-------------+    +-------------+    +-------------+\n'
    '| Service A   |    | Service B   |    | Service C   |\n'
    '| +---------+ |    | +---------+ |    | +---------+ |\n'
    '| | Sidecar |-+----+-| Sidecar |-+----+-| Sidecar | |\n'
    '| +---------+ |    | +---------+ |    | +---------+ |\n'
    '+-------------+    +-------------+    +-------------+\n'
    '      |                  |                  |\n'
    '      +------------------+------------------+\n'
    '                         |\n'
    '               +---------v---------+\n'
    '               |  CONTROL PLANE    |\n'
    '               |  (Istio, Linkerd) |\n'
    '               | Configures all    |\n'
    '               | sidecars centrally|\n'
    '               +-------------------+'
)

pdf.section_title('What Service Mesh Gives You Automatically')
rows = [
    ('Feature', 'Without Mesh', 'With Mesh'),
    ('mTLS', 'Manual cert management', 'Automatic for all services'),
    ('Retries', 'Code in every service', 'Config in mesh'),
    ('Load balancing', 'Manual or via LB', 'Built in'),
    ('Circuit breaking', 'Library in every service', 'Config in mesh'),
    ('Tracing', 'Add library everywhere', 'Automatic trace propagation'),
    ('Traffic splitting', 'Complex routing code', 'Simple config (canary)'),
]
pdf.table_header(rows[0])
for i, row in enumerate(rows[1:]):
    pdf.table_row(row, shade=(i % 2 == 0))

pdf.ln(4)
pdf.section_title('Popular Service Mesh Tools')
pdf.bullet('Istio:', 'Most feature-rich, uses Envoy sidecar, steep learning curve')
pdf.bullet('Linkerd:', 'Lightweight, simpler, good performance, Rust-based proxy')
pdf.bullet('Consul Connect:', 'HashiCorp, integrates with Consul registry')

pdf.info_box(
    'Service mesh adds operational complexity. Use it when you have 10+ services and '
    'need consistent security and observability without burdening development teams.',
    'orange'
)

# ═══════════════════════════════════════════════════════════════
# CHAPTER 13 - EVENT DRIVEN ARCHITECTURE
# ═══════════════════════════════════════════════════════════════
pdf.add_page()
pdf.chapter_title('13.', 'Event-Driven Architecture')

pdf.body(
    'Services communicate by publishing and consuming events rather than calling each other '
    'directly. Services are decoupled - they do not know about each other.'
)

pdf.section_title('Traditional vs Event-Driven')
pdf.code_block(
    'TRADITIONAL (tight coupling):\n'
    'Order Svc --calls--> Payment Svc --calls--> Email Svc\n'
    '  Must all be up. Must know each other. Change in one affects others.\n\n'
    'EVENT-DRIVEN (loose coupling):\n'
    'Order Svc --publishes--> [order.placed event]\n'
    '                               |\n'
    '              +----------------+------------------+\n'
    '              v                v                  v\n'
    '       Payment Svc      Email Svc          Analytics Svc\n'
    '    (subscribes to   (subscribes to      (subscribes to\n'
    '     order.placed)    order.placed)       order.placed)\n\n'
    'Order Service does not know about Payment, Email or Analytics.\n'
    'Add a new service? Just subscribe to the event. No code change in Order Svc.'
)

pdf.section_title('Apache Kafka - The Industry Standard')
pdf.body(
    'Kafka is a distributed event streaming platform. Events are stored durably in topics '
    'and can be replayed. Handles millions of events per second.'
)
pdf.code_block(
    'Kafka Concepts:\n\n'
    '  Topic:      Named stream of events  e.g. "orders", "payments"\n'
    '  Partition:  Topic is split into partitions for parallelism\n'
    '  Producer:   Service that publishes events to a topic\n'
    '  Consumer:   Service that reads events from a topic\n'
    '  Consumer Group: Group of consumers sharing the load\n'
    '  Offset:     Position of a consumer in a partition\n\n'
    '  Topic: "order-events"\n'
    '  +----------+----------+----------+----------+\n'
    '  | Partition 0          | Partition 1          |\n'
    '  | [evt1][evt2][evt3]  | [evt4][evt5][evt6]  |\n'
    '  +----------+----------+----------+----------+\n'
    '  Consumer A reads Partition 0\n'
    '  Consumer B reads Partition 1  <- parallel processing'
)

pdf.section_title('Event Types')
rows = [
    ('Type', 'Example', 'Purpose'),
    ('Domain Event', 'OrderPlaced, UserSignedUp', 'Something happened in the business'),
    ('Command Event', 'SendEmail, ProcessPayment', 'Instruction to do something'),
    ('Integration Event', 'OrderConfirmed (for external)', 'Cross-service communication'),
]
pdf.table_header(rows[0])
for i, row in enumerate(rows[1:]):
    pdf.table_row(row, shade=(i % 2 == 0))

pdf.ln(4)
pdf.section_title('Event Schema - Best Practices')
pdf.code_block(
    '// Good event schema:\n'
    '{\n'
    '  "eventId":   "uuid-1234",          // unique ID\n'
    '  "eventType": "order.placed",        // what happened\n'
    '  "timestamp": "2024-01-15T14:32:05Z",\n'
    '  "version":   "1.0",                // schema version\n'
    '  "source":    "order-service",\n'
    '  "data": {\n'
    '    "orderId": 42,\n'
    '    "userId":  99,\n'
    '    "amount":  150.00,\n'
    '    "items": [...]\n'
    '  }\n'
    '}'
)

pdf.section_title('Challenges of Event-Driven Systems')
rows = [
    ('Challenge', 'Solution'),
    ('Event ordering', 'Use Kafka partition key (same order -> same partition)'),
    ('Duplicate events', 'Make consumers idempotent'),
    ('Schema evolution', 'Use Avro/Protobuf with Schema Registry'),
    ('Dead Letter Queue', 'Failed events go to DLQ for inspection/replay'),
    ('Debugging', 'Distributed tracing with Trace ID in event headers'),
    ('Eventual consistency', 'Design UI to show pending states'),
]
pdf.table_header(rows[0])
for i, row in enumerate(rows[1:]):
    pdf.table_row(row, shade=(i % 2 == 0))

# ═══════════════════════════════════════════════════════════════
# CHAPTER 14 - ANTI-PATTERNS & BEST PRACTICES
# ═══════════════════════════════════════════════════════════════
pdf.add_page()
pdf.chapter_title('14.', 'Anti-Patterns & Best Practices')

pdf.section_title('Common Anti-Patterns (What NOT to Do)')

pdf.sub_title('1. Distributed Monolith')
pdf.body(
    'You split into services but they are still tightly coupled. Deploying one requires '
    'deploying all. Changing one requires changing all. You got the complexity of microservices '
    'without the benefits.'
)
pdf.code_block(
    'Signs of a distributed monolith:\n'
    '  - Services share the same database tables\n'
    '  - Deploying Service A requires deploying Service B too\n'
    '  - All services use the same shared library for everything\n'
    '  - Services call each other synchronously in a long chain'
)

pdf.sub_title('2. Microservices Too Early')
pdf.body(
    'Adopting microservices before your domain is understood. When the domain changes, '
    'you refactor 10 services instead of 1. Start with a monolith, extract services '
    'only when you feel the pain.'
)

pdf.sub_title('3. Chatty Services (Too Many Calls)')
pdf.body(
    'Service A calls Service B 10 times per request. Network latency multiplies. '
    'Design services to minimise chattiness. Fetch needed data in one call or use events.'
)
pdf.code_block(
    'BAD: Order Service makes 10 calls to User Service for one order\n'
    '  GET /user/{id}/name\n'
    '  GET /user/{id}/address\n'
    '  GET /user/{id}/email\n'
    '  ... 7 more calls\n\n'
    'GOOD: One call fetches everything needed\n'
    '  GET /user/{id}?fields=name,address,email'
)

pdf.sub_title('4. Shared Database Anti-Pattern')
pdf.body(
    'Multiple services read/write the same database tables. Creates hidden coupling. '
    'A schema change breaks all services. Each service MUST own its own data.'
)

pdf.sub_title('5. No API Versioning')
pdf.body(
    'Changing an API without versioning breaks all consumers instantly. '
    'Always version your APIs and maintain backward compatibility.'
)
pdf.code_block(
    'BAD:  Change /api/users and break all callers\n\n'
    'GOOD: /api/v1/users  stays unchanged\n'
    '      /api/v2/users  new version with breaking changes\n'
    '      Run both versions in parallel during migration period'
)

pdf.section_title('Best Practices Checklist')

practices = [
    'Design around business capabilities, not technical layers',
    'Each service has its own database - no shared schemas',
    'Version all APIs - never make breaking changes silently',
    'Use async messaging for events, sync HTTP for queries',
    'Implement health check endpoints (/health/live, /health/ready)',
    'Emit structured logs with Trace ID in every log line',
    'Set timeouts on ALL outbound service calls',
    'Implement circuit breakers for all service dependencies',
    'Use an API Gateway as the single entry point',
    'Store configuration in environment variables, not code',
    'Automate testing: unit, integration, contract, E2E',
    'Use CI/CD pipelines - every service deploys independently',
    'Document APIs with OpenAPI/Swagger specs',
    'Use infrastructure-as-code (Terraform, Helm charts)',
    'Design for failure - test with chaos engineering',
    'Monitor the RED metrics for every service',
    'Never hardcode service URLs - use service discovery',
    'Make all write operations idempotent',
]
for p in practices:
    pdf.bullet(f'[ ]  {p}')

pdf.ln(4)
pdf.section_title('When to Use Microservices')
rows = [
    ('Signal', 'Consider Microservices When...'),
    ('Team size', 'Team > 10 developers, coordination friction is high'),
    ('Deployment', 'Small changes require full app redeployment'),
    ('Scaling', 'Different features need very different scaling'),
    ('Technology', 'Need different tech stacks for different features'),
    ('Availability', 'Parts of system must work even if others are down'),
    ('Domain', 'Domain is well-understood with clear boundaries'),
]
pdf.table_header(rows[0])
for i, row in enumerate(rows[1:]):
    pdf.table_row(row, shade=(i % 2 == 0))

pdf.ln(4)
pdf.info_box(
    'Final Reminder: Microservices are a solution to an organisational and scaling problem, '
    'not a technical goal. The question is never "should we use microservices?" but '
    '"do we have the problems that microservices solve?"',
    'blue'
)

# ═══════════════════════════════════════════════════════════════
# FINAL PAGE - QUICK REFERENCE GLOSSARY
# ═══════════════════════════════════════════════════════════════
pdf.add_page()
pdf.chapter_title('', 'Quick Reference Glossary')

terms = [
    ('API Gateway', 'Single entry point that routes requests to appropriate services'),
    ('Bounded Context', 'A boundary within which a domain model is defined and applicable'),
    ('Bulkhead', 'Isolates resources to prevent one failure from consuming everything'),
    ('CAP Theorem', 'Consistency, Availability, Partition Tolerance: pick 2 of 3'),
    ('Canary Release', 'Gradually shift traffic to a new version while monitoring errors'),
    ('Circuit Breaker', 'Stops calling a failing service, allows it time to recover'),
    ('CQRS', 'Separate read and write models for a service'),
    ('Dead Letter Queue', 'Queue where failed/unprocessable messages are sent for inspection'),
    ('Domain Event', 'A record that something significant happened in the business domain'),
    ('Event Sourcing', 'Store history of events instead of current state'),
    ('Eventual Consistency', 'System will become consistent over time, not immediately'),
    ('gRPC', 'High performance RPC framework using Protocol Buffers binary encoding'),
    ('Idempotency', 'Same operation called multiple times produces the same result'),
    ('JWT', 'JSON Web Token: signed token for stateless authentication'),
    ('Kafka', 'Distributed event streaming platform for high-volume message queues'),
    ('Load Balancing', 'Distribute traffic across multiple service instances'),
    ('mTLS', 'Mutual TLS: both client and server authenticate with certificates'),
    ('Outbox Pattern', 'Write DB record and event in same transaction for reliability'),
    ('Rate Limiting', 'Control number of requests a client can make per time window'),
    ('Saga Pattern', 'Sequence of local transactions with compensating transactions on failure'),
    ('Service Discovery', 'Mechanism to find network location of services dynamically'),
    ('Service Mesh', 'Infrastructure layer managing all service-to-service communication'),
    ('Sidecar', 'Helper process deployed alongside service to handle cross-cutting concerns'),
    ('Strangler Fig', 'Gradually replace monolith by extracting services piece by piece'),
    ('12-Factor App', 'Best practices for building scalable, maintainable microservices'),
]

pdf.table_header(['Term', 'Definition'])
for i, (term, defn) in enumerate(terms):
    pdf.table_row([term, defn], shade=(i % 2 == 0))

pdf.ln(6)
pdf.divider()
pdf.set_font('Helvetica', 'B', 11)
pdf.set_text_color(18, 78, 160)
pdf.cell(0, 8, 'Key Tools Reference', ln=True)
pdf.set_text_color(0, 0, 0)

tools = [
    ('Category', 'Tools'),
    ('API Gateway', 'Kong, AWS API Gateway, NGINX, Traefik, Spring Cloud Gateway'),
    ('Service Registry', 'Netflix Eureka, HashiCorp Consul, etcd, Zookeeper'),
    ('Message Broker', 'Apache Kafka, RabbitMQ, AWS SQS/SNS, NATS'),
    ('Tracing', 'Jaeger, Zipkin, AWS X-Ray, Datadog APM'),
    ('Metrics', 'Prometheus, Grafana, Datadog, New Relic'),
    ('Logging', 'ELK Stack, Splunk, Loki, Fluentd'),
    ('Containers', 'Docker, Podman'),
    ('Orchestration', 'Kubernetes (K8s), Docker Swarm, AWS ECS'),
    ('Service Mesh', 'Istio, Linkerd, Consul Connect, AWS App Mesh'),
    ('Circuit Breaker', 'Resilience4j, Netflix Hystrix, Polly (.NET)'),
    ('Auth', 'Keycloak, Auth0, Okta, AWS Cognito'),
    ('Secrets', 'HashiCorp Vault, AWS Secrets Manager, Azure Key Vault'),
    ('CI/CD', 'Jenkins, GitHub Actions, GitLab CI, ArgoCD'),
]
pdf.table_header(tools[0])
for i, row in enumerate(tools[1:]):
    pdf.table_row(row, shade=(i % 2 == 0))

# ───────────────────────────────────────────────────────────────
pdf.output('/Users/mac/task1/Microservices_Team_Guide.pdf')
print('PDF generated: Microservices_Team_Guide.pdf')