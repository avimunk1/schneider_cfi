#!/bin/bash
# Development startup script
# Starts all services (backend, database, frontend) for local development

set -e

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}🚀 Starting Schneider CFI Development Environment${NC}"
echo ""

# Check if Docker is running
if ! docker info > /dev/null 2>&1; then
    echo -e "${YELLOW}⚠️  Docker is not running. Please start Docker Desktop first.${NC}"
    exit 1
fi

# Check if .env file exists
if [ ! -f "backend/.env" ]; then
    echo -e "${YELLOW}⚠️  backend/.env not found. Creating from template...${NC}"
    cp backend/.env.example backend/.env
    echo -e "${YELLOW}⚠️  Please edit backend/.env and add your API keys before continuing.${NC}"
    echo ""
    read -p "Press Enter after you've added your API keys..."
fi

# Start Docker services (backend + database)
echo -e "${GREEN}Starting Docker services (backend + database)...${NC}"
docker compose up -d

# Wait for backend to be healthy
echo -e "${GREEN}Waiting for backend to be ready...${NC}"
max_attempts=30
attempt=0
while [ $attempt -lt $max_attempts ]; do
    if curl -s http://localhost:8000/healthz > /dev/null 2>&1; then
        echo -e "${GREEN}✓ Backend is ready!${NC}"
        break
    fi
    attempt=$((attempt + 1))
    sleep 2
    echo -n "."
done
echo ""

if [ $attempt -eq $max_attempts ]; then
    echo -e "${YELLOW}⚠️  Backend didn't start. Check logs with: docker compose logs backend${NC}"
    exit 1
fi

# Check if node_modules exists
if [ ! -d "node_modules" ]; then
    echo -e "${GREEN}Installing frontend dependencies...${NC}"
    npm install
fi

# Start frontend
echo ""
echo -e "${GREEN}Starting frontend...${NC}"
echo -e "${GREEN}Backend:  http://localhost:8000${NC}"
echo -e "${GREEN}Frontend: http://localhost:5173${NC}"
echo ""
echo -e "${YELLOW}Press Ctrl+C to stop the frontend (Docker services will keep running)${NC}"
echo -e "${YELLOW}To stop all services: docker compose down${NC}"
echo ""

npm run dev

