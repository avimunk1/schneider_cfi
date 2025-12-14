#!/bin/bash
# View logs from Docker services

# Colors for output
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

if [ -z "$1" ]; then
    echo -e "${GREEN}Showing all Docker logs (Ctrl+C to exit)${NC}"
    echo ""
    docker compose logs -f
else
    echo -e "${GREEN}Showing logs for: $1${NC}"
    echo ""
    docker compose logs -f "$1"
fi

