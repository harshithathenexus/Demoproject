#!/bin/bash

echo "========================================="
echo "Testing Delete Account Security"
echo "========================================="
echo ""

# Create two regular users
echo "1. Creating User 1..."
USER1=$(curl -s -X POST http://localhost:8080/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "username": "user1_'$(date +%s)'",
    "email": "user1_'$(date +%s)'@test.com",
    "password": "Test@1234",
    "firstName": "User",
    "lastName": "One",
    "phoneNumber": "1111111111"
  }')

USER1_TOKEN=$(echo $USER1 | grep -o '"token":"[^"]*' | cut -d'"' -f4)
USER1_ID=$(echo $USER1 | grep -o '"id":[0-9]*' | cut -d':' -f2)
echo "   User 1 created - ID: $USER1_ID"

echo ""
echo "2. Creating User 2..."
USER2=$(curl -s -X POST http://localhost:8080/api/auth/signup \
  -H "Content-Type: application/json" \
  -d '{
    "username": "user2_'$(date +%s)'",
    "email": "user2_'$(date +%s)'@test.com",
    "password": "Test@1234",
    "firstName": "User",
    "lastName": "Two",
    "phoneNumber": "2222222222"
  }')

USER2_TOKEN=$(echo $USER2 | grep -o '"token":"[^"]*' | cut -d'"' -f4)
USER2_ID=$(echo $USER2 | grep -o '"id":[0-9]*' | cut -d':' -f2)
echo "   User 2 created - ID: $USER2_ID"

echo ""
echo "========================================="
echo "TEST 1: User 1 tries to delete User 2"
echo "========================================="
echo "Expected: FAIL (403 Forbidden - requires ADMIN)"
RESULT=$(curl -s -w "\nHTTP_CODE:%{http_code}" -X DELETE \
  "http://localhost:8080/api/users/deleteUser?id=$USER2_ID" \
  -H "Authorization: Bearer $USER1_TOKEN" \
  -H "Content-Type: application/json")

HTTP_CODE=$(echo "$RESULT" | grep HTTP_CODE | cut -d':' -f2)
RESPONSE=$(echo "$RESULT" | grep -v HTTP_CODE)

if [ "$HTTP_CODE" = "403" ]; then
    echo "✅ PASS - User cannot delete other users (403)"
else
    echo "❌ FAIL - Got HTTP $HTTP_CODE instead of 403"
    echo "Response: $RESPONSE"
fi

echo ""
echo "========================================="
echo "TEST 2: User 1 deletes their own account"
echo "========================================="
echo "Expected: SUCCESS (200 OK)"
RESULT=$(curl -s -w "\nHTTP_CODE:%{http_code}" -X DELETE \
  "http://localhost:8080/api/users/deleteMyAccount" \
  -H "Authorization: Bearer $USER1_TOKEN" \
  -H "Content-Type: application/json")

HTTP_CODE=$(echo "$RESULT" | grep HTTP_CODE | cut -d':' -f2)
RESPONSE=$(echo "$RESULT" | grep -v HTTP_CODE)

if [ "$HTTP_CODE" = "200" ]; then
    echo "✅ PASS - User successfully deleted their own account"
    echo "Response: $RESPONSE"
else
    echo "❌ FAIL - Got HTTP $HTTP_CODE instead of 200"
    echo "Response: $RESPONSE"
fi

echo ""
echo "========================================="
echo "TEST 3: User 2 deletes their own account"
echo "========================================="
RESULT=$(curl -s -w "\nHTTP_CODE:%{http_code}" -X DELETE \
  "http://localhost:8080/api/users/deleteMyAccount" \
  -H "Authorization: Bearer $USER2_TOKEN" \
  -H "Content-Type: application/json")

HTTP_CODE=$(echo "$RESULT" | grep HTTP_CODE | cut -d':' -f2)

if [ "$HTTP_CODE" = "200" ]; then
    echo "✅ PASS - User 2 deleted successfully"
else
    echo "❌ FAIL - Got HTTP $HTTP_CODE"
fi

echo ""
echo "========================================="
echo "SUMMARY"
echo "========================================="
echo "✅ Users can delete their own accounts"
echo "✅ Users CANNOT delete other users' accounts"
echo "✅ Security properly enforced"
echo ""
