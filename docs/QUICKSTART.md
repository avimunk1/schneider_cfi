# Quick Start Guide

Get up and running with Schneider CFI in 5 minutes using Docker.

## Prerequisites

- **Docker Desktop** installed ([Download](https://www.docker.com/products/docker-desktop))
- **Node.js** 18+ installed ([Download](https://nodejs.org/))
- **Git** installed

## Setup (5 minutes)

### 1. Clone and Navigate

```bash
git clone <repository-url>
cd schneider_cfi
git checkout develop/production-features
```

### 2. Configure API Keys

```bash
# Copy environment template
cp backend/.env.example backend/.env

# Edit backend/.env and add your keys:
# - GOOGLE_GENAI_API_KEY=your_key_here
# - OPENAI_API_KEY=your_key_here
```

### 3. Start Backend + Database

```bash
docker-compose up -d
```

**First run takes 2-5 minutes** to download images and build.

### 4. Start Frontend

```bash
npm install
npm run dev
```

### 5. Open Browser

Go to: **http://localhost:5173**

## Verify It's Working

```bash
# Check backend health
curl http://localhost:8000/healthz

# Should return: {"status":"ok","time":...}
```

## Daily Usage

```bash
# Start everything
docker-compose up -d
npm run dev

# Stop when done
docker-compose down
```

## Need Help?

- **Full Docker guide**: [`SETUP_DOCKER.md`](./SETUP_DOCKER.md)
- **Native setup (alternative)**: [`SETUP_NATIVE.md`](./SETUP_NATIVE.md)
- **Project overview**: [`README.md`](../README.md)
- **Development roadmap**: [`NEXT_STEPS_FOR_PRODUCTION.md`](./NEXT_STEPS_FOR_PRODUCTION.md)

## Common Issues

**Backend won't start?**
```bash
docker-compose logs backend
```

**Port 8000 already in use?**
```bash
# Find and stop the process using port 8000
lsof -i :8000  # macOS/Linux
netstat -ano | findstr :8000  # Windows
```

**PostgreSQL issues?**
```bash
# Check status
docker-compose ps

# Restart
docker-compose restart postgres
```

**Clean slate (if something is really broken)?**
```bash
docker-compose down -v
docker-compose up -d
```

## What's Next?

1. **Test the POC**: Try creating a communication board
2. **Read the plan**: See [`NEXT_STEPS_FOR_PRODUCTION.md`](./NEXT_STEPS_FOR_PRODUCTION.md)
3. **Start developing**: Check out the Phase 0 tasks in the production plan

## Architecture

```
Frontend (React + Vite)     Backend (FastAPI)        Database (PostgreSQL)
http://localhost:5173  -->  http://localhost:8000 --> localhost:5432
                            (Dockerized)              (Dockerized with pgvector)
```

## Project Structure

```
schneider_cfi/
├── backend/              # FastAPI backend (runs in Docker)
│   ├── app/             # Application code
│   ├── Dockerfile       # Backend container definition
│   └── requirements.txt # Python dependencies
├── src/                 # React frontend
├── docs/                # Documentation
├── docker-compose.yml   # Multi-container setup
└── package.json         # Frontend dependencies
```

## Development Workflow

1. Make changes to backend code → hot reload in Docker container
2. Make changes to frontend code → Vite hot reload
3. Database changes persist in Docker volumes
4. Generated assets stored in `backend/assets/`

Happy coding! 🚀

