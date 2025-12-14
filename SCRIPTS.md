# Development Scripts

Convenient scripts for working with the Schneider CFI development environment.

## Quick Reference

```bash
./test-setup.sh   # Test if everything is working
./dev.sh          # Start all services (recommended)
./stop.sh         # Stop all services
./logs.sh         # View Docker logs
```

---

## Scripts for Docker Setup (Recommended)

### `./test-setup.sh` - Test Your Setup

Verifies that everything is installed and working correctly.

```bash
./test-setup.sh
```

**What it checks:**
- ✓ Docker is running
- ✓ docker-compose.yml exists
- ✓ backend/.env exists
- ✓ PostgreSQL starts and is healthy
- ✓ pgvector extension is installed
- ✓ Backend starts and responds
- ✓ Frontend dependencies installed

**When to use:** First time setup, or after making infrastructure changes

---

### `./dev.sh` - Start Development Environment

Starts all services (backend + database + frontend) in one command.

```bash
./dev.sh
```

**What it does:**
1. Checks if Docker is running
2. Creates backend/.env if missing
3. Starts Docker services (backend + PostgreSQL)
4. Waits for backend to be healthy
5. Installs frontend dependencies (if needed)
6. Starts frontend dev server

**Output:**
```
🚀 Starting Schneider CFI Development Environment
Starting Docker services (backend + database)...
Waiting for backend to be ready...
✓ Backend is ready!
Starting frontend...
Backend:  http://localhost:8000
Frontend: http://localhost:5173
```

**To stop:** Press `Ctrl+C` (stops frontend, Docker services continue)

---

### `./stop.sh` - Stop All Services

Stops Docker services (backend + database).

```bash
./stop.sh
```

**What it does:**
- Stops PostgreSQL container
- Stops backend container
- Removes containers (data in volumes is preserved)

**Note:** Frontend needs to be stopped separately with `Ctrl+C`

---

### `./logs.sh` - View Logs

View logs from Docker services.

```bash
# View all logs
./logs.sh

# View specific service logs
./logs.sh backend
./logs.sh postgres
```

**Alternative:** Use docker-compose directly:
```bash
docker-compose logs -f backend
docker-compose logs -f postgres
docker-compose logs --tail=100 backend
```

---

## Scripts for Native Setup (Alternative)

### `backend/start.sh` - Start Backend Natively

For developers who prefer native setup without Docker.

```bash
cd backend
./start.sh
```

**Requirements:**
- Python virtual environment at `backend/.venv`
- PostgreSQL running locally
- backend/.env file configured

**What it does:**
1. Activates Python virtual environment
2. Loads environment variables from .env
3. Starts uvicorn with hot-reload

---

## Manual Commands (For Reference)

### Docker Setup

```bash
# Start services in background
docker-compose up -d

# Start services in foreground (see logs)
docker-compose up

# Stop services
docker-compose down

# View status
docker-compose ps

# Rebuild backend image
docker-compose build backend

# Restart a service
docker-compose restart backend

# View logs
docker-compose logs -f backend
docker-compose logs -f postgres

# Execute command in container
docker-compose exec backend bash
docker-compose exec postgres psql -U dev -d schneider_cfi

# Clean everything (removes volumes!)
docker-compose down -v
```

### Native Setup

```bash
# Backend
cd backend
source .venv/bin/activate
uvicorn app.main:app --reload

# Frontend
npm run dev
```

---

## Typical Workflows

### Daily Development

```bash
# Morning - start everything
./dev.sh

# Work on code...
# Backend and frontend have hot-reload

# Evening - stop services
./stop.sh
```

### Troubleshooting

```bash
# Test if setup is working
./test-setup.sh

# View backend logs
./logs.sh backend

# View database logs
./logs.sh postgres

# Restart backend
docker-compose restart backend

# Clean slate
docker-compose down -v
docker-compose up -d
```

### Testing Changes

```bash
# After changing backend code
# (hot-reload should work automatically)

# After changing dependencies
docker-compose build backend
docker-compose up -d

# After changing database schema
docker-compose down -v  # Warning: deletes data
docker-compose up -d

# After changing frontend dependencies
npm install
# (frontend should auto-reload)
```

---

## Environment Variables

All scripts expect environment variables in `backend/.env`:

```bash
# Required
GOOGLE_GENAI_API_KEY=your_key
OPENAI_API_KEY=your_key

# Auto-configured by Docker
DATABASE_URL=postgresql://dev:devpassword@postgres:5432/schneider_cfi

# Optional (have defaults)
ALLOWED_ORIGIN=http://localhost:5173
ASSETS_PATH=/app/assets
LOG_LEVEL=INFO
```

Copy from template:
```bash
cp backend/.env.example backend/.env
# Then edit and add your keys
```

---

## Windows Notes

### Git Bash / WSL2

Scripts should work as-is in Git Bash or WSL2:

```bash
./dev.sh
./stop.sh
./logs.sh
```

### PowerShell / CMD

Use docker-compose commands directly:

```powershell
# Start
docker-compose up -d

# Stop
docker-compose down

# Logs
docker-compose logs -f backend

# Frontend
npm run dev
```

Or create equivalent `.bat` or `.ps1` scripts.

---

## Script Maintenance

### Adding a New Script

1. Create the script file
2. Make it executable: `chmod +x script-name.sh`
3. Document it here
4. Test on macOS and Windows/WSL2

### Updating Scripts

When updating infrastructure:
- Update `./test-setup.sh` to check new requirements
- Update `./dev.sh` if startup process changes
- Update this README

---

## Troubleshooting

### "Permission denied" when running scripts

```bash
chmod +x dev.sh stop.sh logs.sh test-setup.sh
```

### "Docker is not running"

```bash
# macOS
open -a Docker

# Linux
sudo systemctl start docker

# Windows
# Start Docker Desktop from Start Menu
```

### "Backend didn't start"

```bash
# Check logs
docker-compose logs backend

# Common issues:
# - Missing API keys in backend/.env
# - Port 8000 already in use
# - Docker not enough memory (increase in Docker Desktop settings)
```

### "PostgreSQL connection refused"

```bash
# Wait 30 seconds for healthcheck
docker-compose ps

# Should show "healthy" status
# If not, restart:
docker-compose restart postgres
```

---

## Next Steps

1. **First time?** Run `./test-setup.sh`
2. **Start working:** Run `./dev.sh`
3. **Troubleshooting?** Check logs with `./logs.sh`
4. **Done for the day?** Run `./stop.sh`

---

**Last Updated:** December 14, 2025  
**For:** `develop/production-features` branch

