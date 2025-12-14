#!/bin/bash
# Stop all development services

set -e

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

echo -e "${GREEN}🛑 Stopping Schneider CFI Development Environment${NC}"
echo ""

# Stop Docker services
echo -e "${GREEN}Stopping Docker services...${NC}"
docker-compose down

echo ""
echo -e "${GREEN}✓ All services stopped${NC}"
echo -e "${YELLOW}Note: Frontend (npm) needs to be stopped manually with Ctrl+C${NC}"

