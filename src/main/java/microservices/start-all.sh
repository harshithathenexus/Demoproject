#!/bin/bash

BASE_DIR="$(cd "$(dirname "$0")" && pwd)"

echo "======================================"
echo " Starting All Microservices"
echo "======================================"
echo ""
echo "Order: registration-service → auth-service → user-service → api-gateway"
echo ""

# Start registration-service (port 8081)
echo "[1/4] Starting registration-service on port 8081..."
cd "$BASE_DIR/registration-service"
mvn spring-boot:run &
REG_PID=$!
echo "      PID: $REG_PID"
sleep 15

# Start auth-service (port 8082)
echo "[2/4] Starting auth-service on port 8082..."
cd "$BASE_DIR/auth-service"
mvn spring-boot:run &
AUTH_PID=$!
echo "      PID: $AUTH_PID"
sleep 15

# Start user-service (port 8083)
echo "[3/4] Starting user-service on port 8083..."
cd "$BASE_DIR/user-service"
mvn spring-boot:run &
USER_PID=$!
echo "      PID: $USER_PID"
sleep 15

# Start api-gateway (port 8080)
echo "[4/4] Starting api-gateway on port 8080..."
cd "$BASE_DIR/api-gateway"
mvn spring-boot:run &
GW_PID=$!
echo "      PID: $GW_PID"

echo ""
echo "======================================"
echo " All services started!"
echo "======================================"
echo " registration-service : http://localhost:8081"
echo " auth-service         : http://localhost:8082"
echo " user-service         : http://localhost:8083"
echo " api-gateway          : http://localhost:8080"
echo ""
echo " Test via gateway:"
echo "   POST http://localhost:8080/api/register/signup"
echo "   POST http://localhost:8080/api/auth/login"
echo "   GET  http://localhost:8080/api/users/getAllUsers"
echo "======================================"
echo ""
echo "Press Ctrl+C to stop all services"

wait
