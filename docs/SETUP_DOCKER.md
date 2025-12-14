# Docker Setup Guide (Recommended)

This is the **recommended setup** for all platforms (macOS, Windows, Linux). Docker ensures everyone has the same environment regardless of operating system.

## Prerequisites

### macOS
```bash
# Install Docker Desktop
brew install --cask docker

# Or download from: https://www.docker.com/products/docker-desktop
```

### Windows
1. **Install WSL2** (recommended): https://learn.microsoft.com/en-us/windows/wsl/install
   ```powershell
   wsl --install
   ```

2. **Install Docker Desktop**: https://www.docker.com/products/docker-desktop
   - Make sure to enable WSL2 integration in Docker Desktop settings

### Linux
```bash
# Install Docker
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh

# Install Docker Compose
sudo apt-get install docker-compose-plugin
```

## Setup Steps

### 1. Clone Repository

```bash
git clone <repository-url>
cd schneider_cfi
git checkout develop/production-features
```

### 2. Configure Environment Variables

```bash
# Copy example environment file
cp backend/.env.example backend/.env

# Edit backend/.env and add your API keys
# Required:
# - GOOGLE_GENAI_API_KEY
# - OPENAI_API_KEY
```

You can use any text editor:
```bash
# macOS/Linux
nano backend/.env

# Or use your IDE
code backend/.env
```

### 3. Start Services

```bash
# Start PostgreSQL and Backend
docker-compose up -d

# View logs
docker-compose logs -f

# Or start in foreground to see all output
docker-compose up
```

**First run will take 2-5 minutes** as Docker downloads images and builds the backend.

### 4. Verify Backend is Running

```bash
# Check health endpoint
curl http://localhost:8000/healthz

# Expected response:
# {"status":"ok","time":1234567890}
```

### 5. Setup Frontend

The frontend runs natively (not in Docker) for better hot-reload performance:

```bash
# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will be available at: http://localhost:5173

## Daily Usage

```bash
# Start everything
docker-compose up -d
npm run dev

# Stop services
docker-compose down

# View logs
docker-compose logs -f backend
docker-compose logs -f postgres

# Restart backend after code changes (if hot-reload not working)
docker-compose restart backend

# Access backend shell for debugging
docker-compose exec backend bash

# Access PostgreSQL
docker-compose exec postgres psql -U dev -d schneider_cfi
```

## Database Management

```bash
# View database logs
docker-compose logs postgres

# Connect to PostgreSQL
docker-compose exec postgres psql -U dev -d schneider_cfi

# Run SQL file
docker-compose exec -T postgres psql -U dev -d schneider_cfi < your_script.sql

# Backup database
docker-compose exec postgres pg_dump -U dev schneider_cfi > backup.sql

# Restore database
docker-compose exec -T postgres psql -U dev -d schneider_cfi < backup.sql

# Reset database (WARNING: deletes all data)
docker-compose down -v
docker-compose up -d
```

## Troubleshooting

### Backend won't start
```bash
# Check logs
docker-compose logs backend

# Rebuild backend image
docker-compose build backend
docker-compose up -d
```

### PostgreSQL connection errors
```bash
# Check if PostgreSQL is healthy
docker-compose ps

# Should show: "healthy" status for postgres
# If not, wait 30 seconds for health check

# Restart PostgreSQL
docker-compose restart postgres
```

### Port already in use
```bash
# Find what's using port 8000
lsof -i :8000  # macOS/Linux
netstat -ano | findstr :8000  # Windows

# Either stop the other service or change port in docker-compose.yml
```

### Slow performance on macOS/Windows
This is usually due to volume mounting. Try:

1. **Exclude from antivirus**: Add project folder to exclusions
2. **Optimize Docker Desktop**:
   - Increase CPU/Memory in Docker Desktop settings
   - Enable "Use new Virtualization framework" (macOS)
   - Enable "WSL2 based engine" (Windows)

### Hot reload not working
```bash
# Restart backend
docker-compose restart backend

# Or run without daemon mode to see logs
docker-compose up
```

## Advanced

### Run tests
```bash
# Run backend tests
docker-compose exec backend pytest

# Run with coverage
docker-compose exec backend pytest --cov=app
```

### Install new Python package
```bash
# Add to requirements.txt, then:
docker-compose build backend
docker-compose up -d
```

### Clean everything (fresh start)
```bash
# Remove all containers, volumes, images
docker-compose down -v --rmi local

# Rebuild from scratch
docker-compose build --no-cache
docker-compose up -d
```

## VS Code / Cursor Integration

Install extensions for better Docker experience:
- Docker (Microsoft)
- Remote - Containers
- Dev Containers

You can attach VS Code/Cursor to running containers for debugging.

## Next Steps

Once everything is running:
1. Test the current POC functionality
2. Review [`docs/NEXT_STEPS_FOR_PRODUCTION.md`](./NEXT_STEPS_FOR_PRODUCTION.md)
3. Start with Phase 0 tasks from the plan

## Need Help?

- Check logs: `docker-compose logs -f`
- Restart services: `docker-compose restart`
- Clean slate: `docker-compose down -v && docker-compose up -d`
- See native setup alternatives: [`SETUP_NATIVE.md`](./SETUP_NATIVE.md)

