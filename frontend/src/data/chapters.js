export const chapters = [
  {
    id: 0,
    emoji: "🏙️",
    title: "The Big Picture",
    subtitle: "Monolith vs Microservices",
    color: "#FF6B35",
    bg: "#1a0a00",
    content: {
      analogy: "Think of it like a City vs a Single Giant Building",
      simple: [
        {
          icon: "🏢",
          label: "Monolith (Old Way)",
          text: "One HUGE building where everything happens — kitchen, office, storage, HR — all in one floor. If the kitchen catches fire, the WHOLE building shuts down.",
        },
        {
          icon: "🏙️",
          label: "Microservices (New Way)",
          text: "A CITY with separate buildings — each does ONE job. Kitchen is one building, HR is another, storage is another. If the kitchen burns, the rest of the city still works!",
        },
      ],
      keyPoints: [
        "Each microservice = a small team doing ONE specific job",
        "Can be built, deployed & scaled INDEPENDENTLY",
        "Technology can be different for each service",
        "Fault in one won't crash the whole system",
      ],
      deepDive: {
        title: "How a Monolith Becomes a Microservice System",
        explanation: `In a monolith, all modules (auth, payments, orders, inventory) live in a single deployable unit.
One code change → redeploy everything. One bug → entire system at risk.

With microservices, each module becomes its own independently deployable service.
Teams work in parallel, deploy independently, and scale only what needs scaling.`,
        diagram: `
┌─────────────────────────────────────┐    ┌──────────┐  ┌──────────┐
│           MONOLITH                  │    │  Auth    │  │ Orders   │
│  ┌────────┐ ┌────────┐ ┌─────────┐  │    │ Service  │  │ Service  │
│  │  Auth  │ │Orders  │ │Inventory│  │    └────┬─────┘  └────┬─────┘
│  └────────┘ └────────┘ └─────────┘  │         │              │
│  ┌────────┐ ┌────────┐ ┌─────────┐  │    ┌────▼─────┐  ┌────▼─────┐
│  │Payment │ │ Email  │ │Shipping │  │    │ Payment  │  │Inventory │
│  └────────┘ └────────┘ └─────────┘  │    │ Service  │  │ Service  │
└─────────────────────────────────────┘    └──────────┘  └──────────┘
        ONE deploy for everything            Each deploys independently
`,
        codeExample: {
          label: "Example: Monolith vs Microservice endpoint",
          code: `// MONOLITH — one app handles everything
@RestController
class MonolithController {
    @PostMapping("/order")
    OrderResult placeOrder(OrderRequest req) {
        User user = authService.validate(req.token);   // auth module
        Stock stock = inventoryService.check(req.item); // inventory module
        Payment pay = paymentService.charge(req.card);  // payment module
        emailService.sendConfirmation(user.email);       // email module
        return new OrderResult(pay.id);
    }
}

// MICROSERVICES — Order Service calls others over HTTP
@RestController
class OrderService {
    @PostMapping("/order")
    OrderResult placeOrder(OrderRequest req) {
        // Calls Auth Service via HTTP
        authClient.validate(req.token);
        // Calls Inventory Service via HTTP
        inventoryClient.reserveStock(req.item);
        // Publishes event to message queue
        eventBus.publish(new OrderCreatedEvent(req));
        return new OrderResult(UUID.randomUUID());
    }
}`,
        },
      },
      tradeoffs: [
        { pro: true, text: "Independent scaling — scale only the slow service" },
        { pro: true, text: "Independent deployments — ship features faster" },
        { pro: true, text: "Technology freedom — use Python for ML, Java for APIs" },
        { pro: false, text: "Network latency between services" },
        { pro: false, text: "Distributed system complexity (tracing, debugging)" },
        { pro: false, text: "More infrastructure to manage" },
      ],
    },
  },
  {
    id: 1,
    emoji: "📞",
    title: "How Services Talk",
    subtitle: "Communication Protocols",
    color: "#4ECDC4",
    bg: "#001a18",
    content: {
      analogy: "Like how people communicate — phone call, text, or walkie-talkie",
      simple: [
        {
          icon: "📞",
          label: "HTTP/REST (Phone Call)",
          text: "Synchronous — Service A calls Service B and WAITS for a reply before doing anything else. Like a regular phone call.",
        },
        {
          icon: "📬",
          label: "Message Queue (Mailbox)",
          text: "Asynchronous — Service A drops a message and moves on. Service B reads it when ready. Like email — no waiting!",
        },
        {
          icon: "⚡",
          label: "gRPC (Walkie-Talkie)",
          text: "Super fast, efficient communication. Like a walkie-talkie — compact, quick, great for internal chatter between services.",
        },
      ],
      keyPoints: [
        "Sync = wait for reply | Async = fire and forget",
        "Use async (queues) when speed matters more than instant response",
        "gRPC is faster than REST for internal service-to-service calls",
      ],
      deepDive: {
        title: "Sync vs Async Communication Flow",
        explanation: `Synchronous (REST/gRPC): Service A is BLOCKED until Service B replies.
If Service B is slow or down → Service A hangs or fails.

Asynchronous (Message Queue): Service A publishes a message and continues.
Service B processes it whenever it's ready.
Services are DECOUPLED — B can be down and A still works.`,
        diagram: `
SYNCHRONOUS (REST)
┌──────────┐  HTTP GET /user/42  ┌──────────┐
│ Order    │ ──────────────────► │  User    │
│ Service  │                     │ Service  │
│          │ ◄────────────────── │          │
└──────────┘  {id:42, name:...}  └──────────┘
     WAITS ←────────────────────►

ASYNCHRONOUS (Message Queue)
┌──────────┐  publish("order.created") ┌─────────┐
│ Order    │ ─────────────────────────►│  Queue  │
│ Service  │  (continues immediately)  │(Kafka/  │
└──────────┘                           │RabbitMQ)│
                                       └────┬────┘
                              consume       │
                         ┌──────────────────┘
                         ▼
                   ┌──────────┐
                   │  Email   │
                   │ Service  │ (processes when ready)
                   └──────────┘
`,
        codeExample: {
          label: "REST vs Message Queue example",
          code: `// SYNCHRONOUS — REST call (blocks until response)
// Order Service calling User Service
ResponseEntity<UserDto> user = restTemplate.getForEntity(
    "http://user-service/users/" + userId,
    UserDto.class
);
// If user-service is slow, this thread HANGS here

// ─────────────────────────────────────────────────

// ASYNCHRONOUS — Kafka message (fire and forget)
// Order Service publishes event
kafkaTemplate.send("order-events", new OrderCreatedEvent(
    orderId, userId, items, totalAmount
));
// Order Service continues immediately — no waiting!

// Email Service consumes independently
@KafkaListener(topics = "order-events")
void onOrderCreated(OrderCreatedEvent event) {
    emailService.sendConfirmation(event.userId, event.orderId);
}

// ─────────────────────────────────────────────────

// gRPC — Faster than REST for internal calls
// .proto definition
// service UserService {
//   rpc GetUser (UserRequest) returns (UserResponse);
// }
UserResponse user = userStub.getUser(
    UserRequest.newBuilder().setId(userId).build()
);`,
        },
      },
      tradeoffs: [
        { pro: true, text: "REST: Simple, human-readable, universal tooling" },
        { pro: true, text: "Async: Services are decoupled, more resilient" },
        { pro: true, text: "gRPC: ~7x faster than REST, strongly typed contracts" },
        { pro: false, text: "REST: Tight coupling — caller blocked if callee is slow" },
        { pro: false, text: "Async: Harder to debug, eventual consistency challenges" },
        { pro: false, text: "gRPC: Learning curve, less human-readable (binary protocol)" },
      ],
    },
  },
  {
    id: 2,
    emoji: "🚪",
    title: "The Front Door",
    subtitle: "API Gateway & Service Discovery",
    color: "#FFE66D",
    bg: "#1a1600",
    content: {
      analogy: "Like a Hotel Receptionist + Building Directory",
      simple: [
        {
          icon: "🏨",
          label: "API Gateway (Hotel Receptionist)",
          text: "Every guest (user/client) goes to the SAME front desk. The receptionist checks their ID (auth), controls how many guests enter (rate limiting), and directs them to the right room (routes to correct microservice).",
        },
        {
          icon: "📋",
          label: "Service Discovery (Building Directory)",
          text: "Services change locations (new IPs, containers restart). Service Discovery is the live directory that always knows WHERE each service is currently running.",
        },
      ],
      keyPoints: [
        "API Gateway = single entry point for all clients",
        "Handles: Authentication, Rate Limiting, Caching, Routing",
        "Service Discovery auto-tracks where services live",
        "Without it, services would have to hardcode each other's addresses",
      ],
      deepDive: {
        title: "API Gateway Architecture",
        explanation: `Without an API Gateway, every client must know the address of every service.
When services scale or move (containers restart, new instances spin up), clients break.

The API Gateway is the ONLY endpoint clients know about.
It handles cross-cutting concerns: auth, rate limiting, logging, SSL termination.

Service Discovery (Consul, Eureka, Kubernetes DNS) maintains a live registry.
When Service A wants to call Service B, it asks Discovery: "Where is Service B right now?"`,
        diagram: `
                    ┌─────────────────────────────────┐
   Mobile App ─────►│                                 │
   Web Browser ────►│         API GATEWAY             │──► Rate Limiter
   3rd Party ──────►│  (Kong / AWS API Gateway /      │──► Auth Check
                    │   Spring Cloud Gateway)          │──► SSL Termination
                    └──────────────┬──────────────────┘
                                   │ Routes to...
              ┌────────────────────┼────────────────────┐
              ▼                    ▼                    ▼
       ┌────────────┐      ┌────────────┐      ┌────────────┐
       │   User     │      │  Order     │      │  Payment   │
       │  Service   │      │  Service   │      │  Service   │
       │ :8081      │      │ :8082      │      │ :8083      │
       └────────────┘      └────────────┘      └────────────┘
              │                    │                    │
              └────────────────────┴────────────────────┘
                                   │ All register with...
                          ┌────────▼──────────┐
                          │  SERVICE DISCOVERY │
                          │  (Consul / Eureka) │
                          │  "user-svc → :8081"│
                          │  "order-svc → :8082"│
                          └───────────────────┘
`,
        codeExample: {
          label: "Spring Cloud Gateway route config",
          code: `# application.yml — API Gateway routing rules
spring:
  cloud:
    gateway:
      routes:
        - id: user-service
          uri: lb://USER-SERVICE    # lb:// = load balanced via Eureka
          predicates:
            - Path=/api/users/**
          filters:
            - StripPrefix=1
            - name: RequestRateLimiter
              args:
                redis-rate-limiter.replenishRate: 100
                redis-rate-limiter.burstCapacity: 200

        - id: order-service
          uri: lb://ORDER-SERVICE
          predicates:
            - Path=/api/orders/**
          filters:
            - AuthFilter   # Custom JWT validation filter

# Service registration with Eureka (in each microservice)
eureka:
  client:
    serviceUrl:
      defaultZone: http://eureka-server:8761/eureka/
  instance:
    preferIpAddress: true`,
        },
      },
      tradeoffs: [
        { pro: true, text: "Single entry point — clients only need one URL" },
        { pro: true, text: "Centralized auth, logging, rate limiting" },
        { pro: true, text: "Service Discovery enables dynamic scaling" },
        { pro: false, text: "Gateway is a potential single point of failure (must be HA)" },
        { pro: false, text: "Added network hop increases latency slightly" },
        { pro: false, text: "Gateway can become a bottleneck under extreme load" },
      ],
    },
  },
  {
    id: 3,
    emoji: "🔥",
    title: "When Things Break",
    subtitle: "Resilience Patterns",
    color: "#FF4757",
    bg: "#1a0000",
    content: {
      analogy: "Like electrical safety systems in your home",
      simple: [
        {
          icon: "⚡",
          label: "Circuit Breaker (Electrical Fuse)",
          text: "When a service keeps failing, Circuit Breaker TRIPS — stops sending requests to save the system. After some time, it tests again. Like a fuse that blows to protect your appliances.",
        },
        {
          icon: "🚢",
          label: "Bulkhead Pattern (Ship Compartments)",
          text: "Like a ship divided into watertight sections. If one section floods, others stay dry. Isolate failing services so they don't drag down the whole system.",
        },
        {
          icon: "🔄",
          label: "Retry Pattern",
          text: "If a service fails, try again... but NOT immediately and endlessly. Wait a bit, try again. Set a max retry limit. Don't spam a struggling service!",
        },
        {
          icon: "🏗️",
          label: "Fallback",
          text: "When a service is down, return a safe default response. Like showing cached results when the live database is unavailable.",
        },
      ],
      keyPoints: [
        "Circuit Breaker: Stop → Wait → Test → Resume",
        "Bulkhead: Isolate failures so they don't spread",
        "Retry with backoff: Wait longer between each retry",
        "Always have a fallback plan (default response)",
      ],
      deepDive: {
        title: "Circuit Breaker State Machine",
        explanation: `The Circuit Breaker has 3 states:
CLOSED → Normal operation. Requests pass through. Failure count tracked.
OPEN → Too many failures. All requests FAIL FAST (no waiting). Timer starts.
HALF-OPEN → After timeout, let ONE request through to test if service recovered.

This prevents cascade failures: if Payment Service is down, don't let
Order Service keep waiting and exhaust its thread pool — fail fast instead.`,
        diagram: `
Circuit Breaker State Machine:

   ┌─────────────────────────────────────────────────────────────┐
   │                                                             │
   │  ┌─────────┐   failure threshold   ┌──────────┐            │
   │  │ CLOSED  │ ─────exceeded────────►│  OPEN    │            │
   │  │(normal) │                       │(fail fast│            │
   │  └────┬────┘                       └────┬─────┘            │
   │       │                                 │                  │
   │       │ success                         │ timeout          │
   │       │                                 │ expires          │
   │  ┌────▼──────┐                    ┌─────▼──────┐           │
   │  │ HALF-OPEN │ ◄──────────────────│ HALF-OPEN  │           │
   │  │(test req) │   allow 1 request  │ (testing)  │           │
   │  └───────────┘                    └────────────┘           │
   └─────────────────────────────────────────────────────────────┘

Exponential Backoff Retry:
Attempt 1 → wait 1s → Attempt 2 → wait 2s → Attempt 3 → wait 4s → STOP
`,
        codeExample: {
          label: "Resilience4j Circuit Breaker (Java)",
          code: `// Add to pom.xml: resilience4j-spring-boot3

// Configuration
@Bean
public CircuitBreakerConfig circuitBreakerConfig() {
    return CircuitBreakerConfig.custom()
        .failureRateThreshold(50)          // OPEN after 50% failures
        .waitDurationInOpenState(Duration.ofSeconds(30))  // wait 30s
        .slidingWindowSize(10)             // track last 10 calls
        .build();
}

// Usage with fallback
@CircuitBreaker(name = "paymentService", fallbackMethod = "paymentFallback")
@Retry(name = "paymentService")
public PaymentResult processPayment(PaymentRequest req) {
    return paymentClient.charge(req);
}

// Fallback — called when circuit is OPEN
public PaymentResult paymentFallback(PaymentRequest req, Exception ex) {
    log.warn("Payment service unavailable, queuing for retry: {}", ex.getMessage());
    // Queue for later processing
    pendingPayments.save(new PendingPayment(req));
    return PaymentResult.QUEUED;
}

// Retry config with exponential backoff
# application.yml
resilience4j:
  retry:
    instances:
      paymentService:
        maxAttempts: 3
        waitDuration: 1s
        enableExponentialBackoff: true
        exponentialBackoffMultiplier: 2  # 1s → 2s → 4s`,
        },
      },
      tradeoffs: [
        { pro: true, text: "Circuit Breaker prevents cascade failures system-wide" },
        { pro: true, text: "Fail-fast gives better UX than long timeouts" },
        { pro: true, text: "Retries handle transient network blips automatically" },
        { pro: false, text: "Fallbacks need careful design — stale data can mislead users" },
        { pro: false, text: "Retry storms can overwhelm a recovering service" },
        { pro: false, text: "Circuit Breaker thresholds need tuning per service" },
      ],
    },
  },
  {
    id: 4,
    emoji: "💾",
    title: "The Data Problem",
    subtitle: "Consistency & Distributed Transactions",
    color: "#A29BFE",
    bg: "#0a0018",
    content: {
      analogy: "Like splitting a restaurant bill between multiple people",
      simple: [
        {
          icon: "🎭",
          label: "Saga Pattern (Relay Race)",
          text: "A big transaction is broken into small steps — each service does its part and passes the baton. If step 3 fails, earlier steps run 'compensation' actions (undo). Like a relay race with a plan if someone drops the baton.",
        },
        {
          icon: "⏰",
          label: "Eventual Consistency",
          text: "Not all services update at the same millisecond — and that's OK! Given enough time, all services will eventually agree on the same data. Like Google Docs syncing across devices — briefly out of sync, eventually same.",
        },
        {
          icon: "📝",
          label: "Event Sourcing",
          text: "Instead of saving the current state, save ALL events (like a bank statement vs bank balance). You can replay events to rebuild any past state — great for audit trails.",
        },
        {
          icon: "🔒",
          label: "Idempotency",
          text: "Pressing the elevator button 10 times doesn't call 10 elevators. Idempotent operations = same result no matter how many times you call them. Critical for safe retries!",
        },
      ],
      keyPoints: [
        "Each microservice owns its OWN database — no sharing!",
        "Saga = distributed transactions without 2-phase commit",
        "Eventual consistency is acceptable for most real-world cases",
        "Always design APIs to be idempotent for safe retries",
      ],
      deepDive: {
        title: "Saga Pattern: Choreography vs Orchestration",
        explanation: `RULE #1: Each microservice owns its OWN database. Never share databases.
This means you CANNOT use traditional ACID transactions across services.

The Saga pattern solves this with compensating transactions.
Two styles:
• Choreography: Each service publishes events, others react (no central coordinator)
• Orchestration: A central Saga orchestrator directs each step`,
        diagram: `
SAGA: Order Placement Flow

Step 1: Order Service creates order (PENDING)
   │ publishes OrderCreated event
Step 2: Payment Service charges card
   │ publishes PaymentProcessed OR PaymentFailed
Step 3: Inventory Service reserves stock
   │ publishes StockReserved OR StockUnavailable
Step 4: Order Service updates order (CONFIRMED)

IF Payment FAILS at Step 2 → run compensations:
   ← Cancel the Order (Step 1 compensation)

IF Stock UNAVAILABLE at Step 3 → run compensations:
   ← Refund Payment (Step 2 compensation)
   ← Cancel the Order (Step 1 compensation)

EVENT SOURCING — Store events, not state:
┌──────────────────────────────────────────────────┐
│ Account Events (the truth)                       │
│  1. AccountOpened { balance: 0 }                 │
│  2. MoneyDeposited { amount: 1000 }              │
│  3. MoneyWithdrawn { amount: 200 }               │
│  4. MoneyDeposited { amount: 500 }               │
│                                                  │
│  Current balance = replay all events = $1300     │
└──────────────────────────────────────────────────┘
`,
        codeExample: {
          label: "Saga with Kafka events (Choreography)",
          code: `// Order Service — publishes event after creating order
@Transactional
public Order createOrder(OrderRequest req) {
    Order order = orderRepo.save(new Order(req, OrderStatus.PENDING));

    // Publish event — Payment Service will react
    kafkaTemplate.send("order-events", new OrderCreatedEvent(
        order.id, req.userId, req.items, req.totalAmount
    ));
    return order;
}

// Payment Service — listens and publishes result
@KafkaListener(topics = "order-events")
public void onOrderCreated(OrderCreatedEvent event) {
    try {
        paymentGateway.charge(event.userId, event.totalAmount);
        kafkaTemplate.send("payment-events",
            new PaymentSucceededEvent(event.orderId));
    } catch (PaymentException ex) {
        // Trigger compensation — cancel the order
        kafkaTemplate.send("payment-events",
            new PaymentFailedEvent(event.orderId, ex.getMessage()));
    }
}

// Order Service — listens for payment result (compensation)
@KafkaListener(topics = "payment-events")
public void onPaymentFailed(PaymentFailedEvent event) {
    // COMPENSATING TRANSACTION — undo the order creation
    orderRepo.updateStatus(event.orderId, OrderStatus.CANCELLED);
}

// IDEMPOTENCY — safe to process same event twice
@KafkaListener(topics = "payment-events")
public void processPayment(PaymentEvent event) {
    if (processedEvents.contains(event.eventId)) {
        return; // Already processed — skip
    }
    // ... process ...
    processedEvents.add(event.eventId);
}`,
        },
      },
      tradeoffs: [
        { pro: true, text: "Database-per-service enables true independent deployments" },
        { pro: true, text: "Saga avoids distributed locks and 2-phase commit" },
        { pro: true, text: "Event Sourcing provides complete audit trail" },
        { pro: false, text: "Eventual consistency is hard to reason about for developers" },
        { pro: false, text: "Saga compensation logic doubles the amount of code" },
        { pro: false, text: "Cross-service queries require CQRS/read models" },
      ],
    },
  },
  {
    id: 5,
    emoji: "📦",
    title: "Packaging & Shipping",
    subtitle: "Containers, Docker & Kubernetes",
    color: "#00B894",
    bg: "#001510",
    content: {
      analogy: "Like shipping containers on cargo ships",
      simple: [
        {
          icon: "📦",
          label: "Docker Container (Shipping Container)",
          text: "Package your service + ALL its dependencies into a single box. It runs the SAME way on your laptop, staging server, and production. No more 'it works on my machine!'",
        },
        {
          icon: "🚢",
          label: "Container Image vs VM",
          text: "VM = Shipping an entire truck just to carry a small package. Container = Just the package, shares the ship (OS) with others. Much lighter, faster to start!",
        },
        {
          icon: "🎮",
          label: "Kubernetes (The Harbor Master)",
          text: "Manages THOUSANDS of containers. Auto-restarts crashed containers, auto-scales when traffic spikes, distributes load. You just say 'I want 5 copies of this service' — K8s handles the rest.",
        },
        {
          icon: "🗄️",
          label: "Container Registry",
          text: "Like Docker Hub or ECR — a warehouse to store and version your container images. Teams pull from here to deploy.",
        },
      ],
      keyPoints: [
        "Docker: Package once, run anywhere",
        "Container = lightweight, shares OS | VM = heavy, has its own OS",
        "Kubernetes: Auto-deploy, auto-scale, auto-heal",
        "Container Registry: Centralized storage for images",
      ],
      deepDive: {
        title: "Docker → Kubernetes Deployment Pipeline",
        explanation: `Docker builds an IMAGE from your Dockerfile.
An image is like a recipe — it's immutable. A running image is a CONTAINER.

Kubernetes (K8s) orchestrates containers across many machines.
Key K8s concepts:
• Pod = one or more containers running together (smallest deployable unit)
• Deployment = manages multiple identical pod replicas
• Service = stable network endpoint in front of pods (pods come and go)
• HPA = Horizontal Pod Autoscaler — auto-scales based on CPU/memory`,
        diagram: `
                    ┌─────────────────────────────────────────┐
                    │         KUBERNETES CLUSTER              │
                    │                                         │
  git push ──►  CI/CD  ──► docker build  ──► push to registry│
                    │                                         │
                    │  ┌──────────── Node 1 ──────────────┐  │
                    │  │  [Pod] [Pod] [Pod]  user-service  │  │
                    │  └──────────────────────────────────┘  │
                    │  ┌──────────── Node 2 ──────────────┐  │
                    │  │  [Pod] [Pod]  order-service       │  │
                    │  └──────────────────────────────────┘  │
                    │  ┌──────────── Node 3 ──────────────┐  │
                    │  │  [Pod]  payment-service           │  │
                    │  └──────────────────────────────────┘  │
                    │                                         │
                    │   HPA: CPU > 70% → spin up more Pods   │
                    └─────────────────────────────────────────┘
`,
        codeExample: {
          label: "Dockerfile + Kubernetes Deployment YAML",
          code: `# Dockerfile — builds the container image
FROM eclipse-temurin:21-jre-alpine AS runtime
WORKDIR /app
COPY target/user-service.jar app.jar
EXPOSE 8081
ENTRYPOINT ["java", "-jar", "app.jar"]

# Build & push commands:
# docker build -t myregistry/user-service:v1.2 .
# docker push myregistry/user-service:v1.2

---
# kubernetes/deployment.yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: user-service
spec:
  replicas: 3                    # Run 3 pods always
  selector:
    matchLabels:
      app: user-service
  template:
    spec:
      containers:
      - name: user-service
        image: myregistry/user-service:v1.2
        ports:
        - containerPort: 8081
        resources:
          requests:
            cpu: "250m"
            memory: "256Mi"
          limits:
            cpu: "500m"
            memory: "512Mi"
        readinessProbe:          # Don't send traffic until ready
          httpGet:
            path: /actuator/health
            port: 8081

---
# Horizontal Pod Autoscaler
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: user-service-hpa
spec:
  scaleTargetRef:
    name: user-service
  minReplicas: 2
  maxReplicas: 10
  metrics:
  - type: Resource
    resource:
      name: cpu
      target:
        averageUtilization: 70  # Scale up when CPU > 70%`,
        },
      },
      tradeoffs: [
        { pro: true, text: "Containers: Consistent environment from dev to prod" },
        { pro: true, text: "K8s auto-healing: crashed pods restart automatically" },
        { pro: true, text: "K8s auto-scaling: handles traffic spikes without manual intervention" },
        { pro: false, text: "Kubernetes has a steep learning curve" },
        { pro: false, text: "Running K8s locally requires significant resources" },
        { pro: false, text: "Debugging containerized apps is harder than local processes" },
      ],
    },
  },
  {
    id: 6,
    emoji: "🚀",
    title: "Deployment Strategies",
    subtitle: "Blue-Green & Continuous Delivery",
    color: "#6C5CE7",
    bg: "#08001a",
    content: {
      analogy: "Like switching a road diversion without closing traffic",
      simple: [
        {
          icon: "🔵🟢",
          label: "Blue-Green Deployment",
          text: "Run TWO identical environments. Blue = live production. Green = new version being tested. Once Green is ready, flip the switch — all traffic moves to Green instantly. If something breaks, flip back to Blue. Zero downtime!",
        },
        {
          icon: "🏃",
          label: "Continuous Delivery",
          text: "Because each microservice is small and independent, you can deploy just ONE service without touching others. Ship features daily instead of quarterly big-bang releases!",
        },
        {
          icon: "☁️",
          label: "Serverless Microservices",
          text: "Don't manage servers at all! Just upload your function code. Cloud runs it when needed, scales automatically, you pay per use. AWS Lambda, Google Cloud Functions.",
        },
      ],
      keyPoints: [
        "Blue-Green: Two envs, instant traffic switch, easy rollback",
        "Microservices enable smaller, safer, faster deployments",
        "Serverless = no server management, auto-scale, pay-per-use",
        "12-Factor App principles guide cloud-native microservice design",
      ],
      deepDive: {
        title: "Deployment Strategy Comparison",
        explanation: `Blue-Green: Zero downtime, instant rollback. Cost: 2x infrastructure.
Canary: Gradually shift traffic (5% → 25% → 100%). Catch bugs early with real traffic.
Rolling Update: Replace pods one-by-one. Default K8s strategy. Brief period of mixed versions.
Feature Flags: Deploy code without activating it. Turn features on/off without deploying.`,
        diagram: `
BLUE-GREEN DEPLOYMENT:
                     ┌─────────────────────────────┐
   All Traffic ─────►│      LOAD BALANCER          │
                     └──────────────┬──────────────┘
                                    │
              ┌─────────────────────┤
              │ flip switch         │
              ▼                     ▼
   ┌──────────────────┐  ┌──────────────────┐
   │  BLUE (v1.0)     │  │  GREEN (v1.1)    │
   │  ● Active        │  │  ○ Standby       │
   │  (current prod)  │  │  (new version    │
   └──────────────────┘  │   being tested)  │
                         └──────────────────┘
   After switch: Green becomes active, Blue becomes standby

CANARY DEPLOYMENT:
   95% traffic ──► [v1.0 pods x 19]
    5% traffic ──► [v1.1 pods x 1]   ← Monitor errors
   If OK: 25%/75%, then 50%/50%, then 100% v1.1
`,
        codeExample: {
          label: "GitHub Actions CI/CD Pipeline",
          code: `# .github/workflows/deploy.yml
name: Deploy User Service

on:
  push:
    branches: [main]
    paths: ['user-service/**']  # Only trigger for this service

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Run tests
        run: cd user-service && mvn test

  build-push:
    needs: test
    steps:
      - name: Build & push Docker image
        run: |
          docker build -t $REGISTRY/user-service:\\${{ github.sha }} .
          docker push $REGISTRY/user-service:\\${{ github.sha }}

  deploy-canary:
    needs: build-push
    steps:
      - name: Deploy 10% canary
        run: |
          kubectl set image deployment/user-service-canary \\
            user-service=$REGISTRY/user-service:\\${{ github.sha }}

      - name: Wait and check error rate
        run: |
          sleep 300  # wait 5 minutes
          ERROR_RATE=$(kubectl exec prometheus -- \\
            promtool query instant 'rate(http_errors_total[5m])')
          [ "$ERROR_RATE" -lt "0.01" ]  # Fail if >1% errors

  deploy-full:
    needs: deploy-canary
    steps:
      - name: Promote canary to full production
        run: |
          kubectl set image deployment/user-service \\
            user-service=$REGISTRY/user-service:\\${{ github.sha }}`,
        },
      },
      tradeoffs: [
        { pro: true, text: "Blue-Green: Instant rollback — flip back in seconds" },
        { pro: true, text: "Canary: Catch bugs with real traffic before full rollout" },
        { pro: true, text: "Serverless: Zero ops overhead, true pay-per-use scaling" },
        { pro: false, text: "Blue-Green: Requires double infrastructure cost" },
        { pro: false, text: "Canary: Complex to implement without service mesh" },
        { pro: false, text: "Serverless: Cold starts, vendor lock-in, 15min execution limit" },
      ],
    },
  },
  {
    id: 7,
    emoji: "🔭",
    title: "Seeing What's Happening",
    subtitle: "Observability & Service Mesh",
    color: "#FD79A8",
    bg: "#1a0010",
    content: {
      analogy: "Like CCTV cameras + GPS tracking for your entire city",
      simple: [
        {
          icon: "📊",
          label: "Centralized Logging",
          text: "100 services = 100 log files. Impossible to check one by one! Centralized logging (ELK Stack, Datadog) collects ALL logs in one searchable place. Like a city's CCTV control room.",
        },
        {
          icon: "🗺️",
          label: "Distributed Tracing",
          text: "A user request might touch 10 services. Tracing follows the request through ALL of them with a unique ID — like GPS tracking a delivery across multiple warehouses. Tools: Jaeger, Zipkin.",
        },
        {
          icon: "🕸️",
          label: "Service Mesh (Istio)",
          text: "A dedicated layer that handles ALL service-to-service communication: traffic routing, retries, security, observability — without changing your app code. Like invisible infrastructure plumbing.",
        },
        {
          icon: "📡",
          label: "Reverse Proxy",
          text: "Sits in front of your services. Handles SSL, load balancing, caching. Clients never talk to services directly. Like a bouncer who also gives directions.",
        },
      ],
      keyPoints: [
        "You CANNOT debug 50 microservices without proper observability",
        "Always: Logs + Metrics + Traces (the three pillars)",
        "Service Mesh offloads cross-cutting concerns from app code",
        "Distributed tracing is essential for finding bottlenecks",
      ],
      deepDive: {
        title: "The Three Pillars of Observability",
        explanation: `LOGS: What happened? Text records of discrete events.
  → "User 42 login failed at 14:23:01 — invalid password"

METRICS: How is the system performing? Numeric measurements over time.
  → "Order service: 1200 req/sec, p99 latency: 180ms, error rate: 0.2%"

TRACES: Why is it slow? Follow a single request across all services.
  → "GET /checkout took 2.3s: user-svc(20ms) → inventory(1800ms!) → payment(480ms)"

The trace above immediately shows inventory service is the bottleneck.`,
        diagram: `
Request: POST /checkout (trace-id: abc123)

[API Gateway]     ──  8ms
  └─[Order Svc]   ── 12ms
      ├─[User Svc]  ── 45ms  (auth check)
      ├─[Inventory] ── 1800ms ← SLOW! (bottleneck found!)
      └─[Payment]   ── 480ms

Total: 2345ms — without tracing you'd never find it!

┌────────────────────────────────────────────────┐
│  OBSERVABILITY STACK                           │
│                                                │
│  Logs   → ELK Stack (Elasticsearch/Kibana)     │
│  Metrics→ Prometheus + Grafana dashboards      │
│  Traces → Jaeger / Zipkin                      │
│                                                │
│  All-in-one: Datadog, New Relic, Dynatrace     │
└────────────────────────────────────────────────┘
`,
        codeExample: {
          label: "Spring Boot Observability Setup",
          code: `// pom.xml dependencies
// spring-boot-starter-actuator
// micrometer-registry-prometheus
// spring-cloud-starter-sleuth (distributed tracing)

# application.yml
management:
  endpoints:
    web:
      exposure:
        include: health,info,prometheus,metrics
  metrics:
    export:
      prometheus:
        enabled: true

# Structured logging with trace ID injection
logging:
  pattern:
    console: "%d{ISO8601} [%X{traceId}/%X{spanId}] %-5level %logger{36} - %msg%n"

# Every log line now includes the trace ID automatically:
# 2024-01-15T14:23:01 [abc123/def456] INFO  OrderService - Order created: #789
# 2024-01-15T14:23:01 [abc123/ghi789] INFO  PaymentService - Charging card for order #789
# Same traceId = same user request across services!

// Custom business metric
@Autowired MeterRegistry registry;

public Order createOrder(OrderRequest req) {
    Order order = orderRepo.save(...);

    // Track business metrics
    registry.counter("orders.created", "status", "success").increment();
    registry.timer("orders.processing.time").record(duration, MILLISECONDS);

    return order;
}`,
        },
      },
      tradeoffs: [
        { pro: true, text: "Distributed tracing pinpoints latency bottlenecks instantly" },
        { pro: true, text: "Centralized logs make debugging across services feasible" },
        { pro: true, text: "Service Mesh adds observability without app code changes" },
        { pro: false, text: "Observability stack itself is complex and costly to run" },
        { pro: false, text: "High-cardinality metrics are expensive in Prometheus/Datadog" },
        { pro: false, text: "Service Mesh (Istio) adds latency and significant complexity" },
      ],
    },
  },
  {
    id: 8,
    emoji: "🔐",
    title: "Security & Config",
    subtitle: "Auth, Secrets & Configuration",
    color: "#FDCB6E",
    bg: "#1a1000",
    content: {
      analogy: "Like ID badges, security guards, and a master key system",
      simple: [
        {
          icon: "🎫",
          label: "JWT + OAuth (ID Badges)",
          text: "JWT = a digital badge with your identity and permissions. OAuth = the system that issues badges. API Gateway verifies the badge before letting you into any service. Services trust the gateway's verification.",
        },
        {
          icon: "📖",
          label: "API Documentation",
          text: "With 50 services built by different teams, EVERYONE must document their APIs (Swagger/OpenAPI). Otherwise teams can't use each other's services. Like a company directory.",
        },
        {
          icon: "⚙️",
          label: "Configuration Management",
          text: "Don't hardcode DB passwords, API keys in code! Use a config server (Spring Cloud Config, AWS Parameter Store). All services pull their config from one place. Change once, applied everywhere.",
        },
        {
          icon: "🔢",
          label: "API Versioning",
          text: "When you update a service's API, OLD clients still need to work. Version your APIs (/v1/users, /v2/users). Never break existing contracts — it's like changing a phone number without telling anyone!",
        },
      ],
      keyPoints: [
        "JWT: Stateless auth token — no session storage needed",
        "Never hardcode secrets — use environment variables or secret managers",
        "Document EVERY API — other teams are your customers",
        "Version APIs to avoid breaking existing clients",
      ],
      deepDive: {
        title: "JWT Flow & Secrets Management",
        explanation: `JWT (JSON Web Token) is stateless — the token itself contains the user's identity.
Structure: Header.Payload.Signature (base64 encoded, dot-separated)
Payload contains: userId, roles, expiry. Services verify the SIGNATURE without a DB call.

Never store secrets in code, git, or environment variables in Dockerfiles!
Use: AWS Secrets Manager, HashiCorp Vault, K8s Secrets.`,
        diagram: `
JWT AUTHENTICATION FLOW:

  Client          API Gateway         Any Microservice
    │                  │                    │
    │── POST /login ──►│                    │
    │                  │── validate creds ──┤
    │◄── JWT token ────│                    │
    │                  │                    │
    │── GET /orders ──►│                    │
    │   Bearer: JWT    │                    │
    │                  │ verify JWT         │
    │                  │ (no DB call!)      │
    │                  │── GET /orders ────►│
    │                  │   X-User-Id: 42   │
    │                  │   X-Roles: ADMIN  │
    │◄─── orders ──────│◄── orders ────────│

JWT Payload (decoded):
{
  "sub": "user-42",
  "roles": ["USER", "PREMIUM"],
  "exp": 1705324800,
  "iss": "auth-service"
}
`,
        codeExample: {
          label: "JWT validation + Secrets management",
          code: `// JWT Filter in API Gateway
@Component
public class JwtAuthFilter implements GatewayFilter {

    public Mono<Void> filter(ServerWebExchange exchange, GatewayFilterChain chain) {
        String token = extractToken(exchange.getRequest());

        try {
            Claims claims = Jwts.parserBuilder()
                .setSigningKey(secretKey)  // Verify signature
                .build()
                .parseClaimsJws(token)
                .getBody();

            // Forward user info to downstream services via headers
            // Services trust these headers — they came from the gateway
            ServerHttpRequest request = exchange.getRequest().mutate()
                .header("X-User-Id", claims.getSubject())
                .header("X-User-Roles", claims.get("roles", String.class))
                .build();

            return chain.filter(exchange.mutate().request(request).build());
        } catch (JwtException e) {
            return unauthorized(exchange);
        }
    }
}

// ─────────────────────────────────────────
// NEVER do this:
String dbPassword = "mySecret123";  // ❌ hardcoded

// CORRECT — fetch from AWS Secrets Manager
@Value("${spring.datasource.password}")  // ✅ injected from config
String dbPassword;

# application.yml — points to Secrets Manager, no real secrets here
spring:
  config:
    import: aws-secretsmanager:/prod/myapp/db-credentials
  datasource:
    username: \${db.username}
    password: \${db.password}   # Resolved at runtime from Secrets Manager`,
        },
      },
      tradeoffs: [
        { pro: true, text: "JWT: Stateless auth — services don't need to call auth DB" },
        { pro: true, text: "Secrets Manager: Rotate credentials without redeploying apps" },
        { pro: true, text: "API versioning: Break nothing, evolve contracts safely" },
        { pro: false, text: "JWT: Cannot invalidate tokens before expiry (logout problem)" },
        { pro: false, text: "Config Server: Another service to keep highly available" },
        { pro: false, text: "API versioning: Technical debt — maintaining v1 and v2 forever" },
      ],
    },
  },
  {
    id: 9,
    emoji: "🧭",
    title: "Design Principles",
    subtitle: "DDD, 12-Factor & More",
    color: "#55EFC4",
    bg: "#001a0f",
    content: {
      analogy: "The rulebook for building microservices that actually work",
      simple: [
        {
          icon: "🗺️",
          label: "Bounded Context (DDD)",
          text: "'Customer' means something different to the billing team vs the shipping team. Each microservice owns its definition. Clear boundaries = less confusion = fewer bugs.",
        },
        {
          icon: "🌱",
          label: "Strangler Pattern",
          text: "Can't rewrite your monolith overnight? Strangle it slowly! Build new features as microservices, redirect traffic gradually, until the old monolith is fully replaced. Like a vine slowly taking over an old tree.",
        },
        {
          icon: "🖥️",
          label: "Micro Frontends",
          text: "Apply microservices thinking to the UI too! Different teams own different UI sections. Amazon's homepage has sections built and deployed by completely separate teams.",
        },
        {
          icon: "📋",
          label: "12-Factor App",
          text: "12 golden rules for cloud-native apps: store config in env variables, treat logs as streams, keep dev/prod identical, scale out via processes, etc. The bible of microservice design.",
        },
        {
          icon: "⚖️",
          label: "CAP Theorem",
          text: "In a distributed system, you can only guarantee 2 of 3: Consistency, Availability, Partition Tolerance. You MUST choose your trade-off based on your business needs.",
        },
      ],
      keyPoints: [
        "Bounded Context: Each service has its own definition of domain terms",
        "Strangler: Migrate monolith to microservices incrementally",
        "12-Factor: The gold standard for cloud-native app design",
        "CAP: Pick 2 of 3 — know your trade-offs consciously",
      ],
      deepDive: {
        title: "CAP Theorem + 12-Factor App",
        explanation: `CAP Theorem: In a distributed system, you can only guarantee TWO of three:
• Consistency (C): Every read gets the most recent write
• Availability (A): Every request gets a response (might not be latest)
• Partition Tolerance (P): System works even if network splits

P is always required in distributed systems. So really: choose C or A.
  → Banking system: Choose CP (consistency over availability — no stale balances)
  → Social media likes: Choose AP (availability over consistency — stale count is fine)

12-Factor App principles that matter most for microservices:
  III: Config stored in environment (not code)
  IV: Treat backing services as attached resources
  VI: Execute app as stateless processes
  VIII: Concurrency — scale out via the process model
  XI: Logs as event streams (don't manage log files)`,
        diagram: `
CAP Theorem — Pick 2:
         Consistency
              ▲
             /│\\
            / │ \\
           /  │  \\
          /   │   \\
         / CA │ CP  \\
        /     │      \\
Availability──┼──Partition
              AP      Tolerance

Real examples:
  CP: HBase, Zookeeper, MongoDB (strict mode)
      "I'd rather fail than give wrong data"
  AP: CouchDB, Cassandra, DynamoDB
      "I'd rather give stale data than fail"

STRANGLER FIG PATTERN — Migrating a monolith:

Phase 1: Monolith handles everything
Phase 2: Route new feature to microservice
Phase 3: Carve out more pieces
Phase 4: Monolith is fully replaced (strangled)

  [User] → [Proxy] → [Monolith]          (Phase 1)
  [User] → [Proxy] → [Monolith]          (Phase 2)
                  └──► [Auth Microservice]
  [User] → [Proxy] → [Orders Microservice] (Phase 4)
                  └──► [Auth Microservice]
                  └──► [Payment Microservice]
`,
        codeExample: {
          label: "12-Factor config + Bounded Context example",
          code: `// FACTOR III: Config in environment, not code
// ❌ BAD — hardcoded config
public class BadConfig {
    String dbUrl = "jdbc:postgresql://prod-db:5432/orders";
    String apiKey = "sk-live-abc123";
}

// ✅ GOOD — 12-Factor config from environment
@ConfigurationProperties(prefix = "app")
public class AppConfig {
    private String dbUrl;     // from env: APP_DB_URL
    private String apiKey;    // from env: APP_API_KEY
}

// ─────────────────────────────────────────────────
// BOUNDED CONTEXT — "Customer" means different things

// In Billing Service, Customer is:
public class BillingCustomer {
    Long id;
    String name;
    CreditCard defaultCard;
    List<Invoice> invoices;
    TaxId taxId;              // billing-specific
}

// In Shipping Service, Customer is:
public class ShippingCustomer {
    Long id;
    String name;
    List<Address> addresses;  // shipping-specific
    DeliveryPreferences prefs;
}

// Each service owns its own definition — no shared "Customer" model
// Communication happens via events with minimal shared fields

// FACTOR VI: Stateless processes
// ❌ BAD — state stored in memory (breaks with multiple instances)
public class SessionService {
    private Map<String, UserSession> sessions = new HashMap<>();
}

// ✅ GOOD — state in external store (Redis)
@Autowired RedisTemplate<String, UserSession> redis;
public void saveSession(String token, UserSession session) {
    redis.opsForValue().set("session:" + token, session, 30, MINUTES);
}`,
        },
      },
      tradeoffs: [
        { pro: true, text: "DDD Bounded Contexts reduce cross-team coupling" },
        { pro: true, text: "Strangler Pattern reduces migration risk vs big-bang rewrite" },
        { pro: true, text: "12-Factor ensures services are cloud-portable and scalable" },
        { pro: false, text: "DDD requires deep domain knowledge and team alignment" },
        { pro: false, text: "Strangler Pattern is slow — can take years for large monoliths" },
        { pro: false, text: "CAP forces hard trade-offs — no perfect solution exists" },
      ],
    },
  },
];
