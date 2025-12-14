#!/bin/bash
# Test script to verify the development environment is working correctly

set -e

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}🧪 Testing Schneider CFI Setup${NC}"
echo ""

# Test 1: Check if Docker is running
echo -n "1. Checking Docker... "
if docker info > /dev/null 2>&1; then
    echo -e "${GREEN}✓${NC}"
else
    echo -e "${RED}✗${NC}"
    echo -e "${RED}   Docker is not running. Please start Docker Desktop.${NC}"
    exit 1
fi

# Test 2: Check if docker-compose file exists
echo -n "2. Checking docker-compose.yml... "
if [ -f "docker-compose.yml" ]; then
    echo -e "${GREEN}✓${NC}"
else
    echo -e "${RED}✗${NC}"
    echo -e "${RED}   docker-compose.yml not found${NC}"
    exit 1
fi

# Test 3: Check if .env file exists
echo -n "3. Checking backend/.env... "
if [ -f "backend/.env" ]; then
    echo -e "${GREEN}✓${NC}"
else
    echo -e "${YELLOW}⚠️${NC}"
    echo -e "${YELLOW}   backend/.env not found. Copy from backend/.env.example${NC}"
fi

# Test 4: Start Docker services
echo -n "4. Starting Docker services... "
docker compose up -d > /dev/null 2>&1
echo -e "${GREEN}✓${NC}"

# Test 5: Wait for PostgreSQL
echo -n "5. Waiting for PostgreSQL... "
max_attempts=30
attempt=0
while [ $attempt -lt $max_attempts ]; do
    if docker compose exec -T postgres pg_isready -U dev > /dev/null 2>&1; then
        echo -e "${GREEN}✓${NC}"
        break
    fi
    attempt=$((attempt + 1))
    sleep 1
done

if [ $attempt -eq $max_attempts ]; then
    echo -e "${RED}✗${NC}"
    echo -e "${RED}   PostgreSQL didn't start${NC}"
    exit 1
fi

# Test 6: Check pgvector extension
echo -n "6. Checking pgvector extension... "
if docker compose exec -T postgres psql -U dev -d schneider_cfi -c "SELECT * FROM pg_extension WHERE extname = 'vector';" | grep -q "vector"; then
    echo -e "${GREEN}✓${NC}"
else
    echo -e "${RED}✗${NC}"
    echo -e "${RED}   pgvector extension not found${NC}"
fi

# Test 7: Wait for backend
echo -n "7. Waiting for backend... "
max_attempts=30
attempt=0
while [ $attempt -lt $max_attempts ]; do
    if curl -s http://localhost:8000/healthz > /dev/null 2>&1; then
        echo -e "${GREEN}✓${NC}"
        break
    fi
    attempt=$((attempt + 1))
    sleep 2
done

if [ $attempt -eq $max_attempts ]; then
    echo -e "${RED}✗${NC}"
    echo -e "${RED}   Backend didn't start. Check logs: docker compose logs backend${NC}"
    exit 1
fi

# Test 8: Test backend health endpoint
echo -n "8. Testing backend health endpoint... "
response=$(curl -s http://localhost:8000/healthz)
if echo "$response" | grep -q "ok"; then
    echo -e "${GREEN}✓${NC}"
    echo -e "   Response: $response"
else
    echo -e "${RED}✗${NC}"
    echo -e "${RED}   Unexpected response: $response${NC}"
fi

# Test 9: Check frontend dependencies
echo -n "9. Checking frontend dependencies... "
if [ -d "node_modules" ]; then
    echo -e "${GREEN}✓${NC}"
else
    echo -e "${YELLOW}⚠️${NC}"
    echo -e "${YELLOW}   Run 'npm install' to install frontend dependencies${NC}"
fi

echo ""
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}✓ Setup test complete!${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo "Next steps:"
echo "  1. If frontend deps not installed: npm install"
echo "  2. Start frontend: npm run dev"
echo "  3. Open http://localhost:5173"
echo ""
echo "Useful commands:"
echo "  ./dev.sh        - Start all services"
echo "  ./stop.sh       - Stop all services"
echo "  ./logs.sh       - View logs"
echo "  docker compose logs backend  - View backend logs"
echo "  docker compose logs postgres - View database logs"
echo ""

