# Native Setup Guide (Alternative to Docker)

This guide is for developers who prefer native development without Docker. 

**Note:** Docker is recommended for cross-platform consistency, especially for Windows users. See [`SETUP_DOCKER.md`](./SETUP_DOCKER.md).

## Prerequisites

### macOS

```bash
# Install Homebrew (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Python 3.11
brew install python@3.11

# Install PostgreSQL 16
brew install postgresql@16

# Install UV (fast Python package manager)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install Node.js
brew install node
```

### Windows (Native - Not Recommended)

```powershell
# Install Python 3.11
# Download from: https://www.python.org/downloads/

# Install PostgreSQL 16
# Download from: https://www.postgresql.org/download/windows/

# Install UV
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# Install Node.js
# Download from: https://nodejs.org/
```

**Windows Users:** We **strongly recommend** using WSL2 + Docker instead. See [`SETUP_DOCKER.md`](./SETUP_DOCKER.md).

### Linux (Ubuntu/Debian)

```bash
# Install Python 3.11
sudo apt update
sudo apt install python3.11 python3.11-dev python3-pip

# Install PostgreSQL 16 with pgvector
sudo apt install postgresql-16 postgresql-server-dev-16
sudo apt install postgresql-16-pgvector

# Install UV
curl -LsSf https://astral.sh/uv/install.sh | sh

# Install Node.js
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install -y nodejs
```

## Setup Steps

### 1. Clone Repository

```bash
git clone <repository-url>
cd schneider_cfi
git checkout develop/production-features
```

### 2. Setup PostgreSQL

#### macOS
```bash
# Start PostgreSQL
brew services start postgresql@16

# Create database
createdb schneider_cfi

# Install pgvector extension
psql schneider_cfi -c "CREATE EXTENSION vector;"

# Verify
psql schneider_cfi -c "SELECT * FROM pg_extension WHERE extname = 'vector';"
```

#### Linux
```bash
# Start PostgreSQL
sudo systemctl start postgresql
sudo systemctl enable postgresql

# Create user and database
sudo -u postgres psql << EOF
CREATE DATABASE schneider_cfi;
CREATE USER dev WITH PASSWORD 'devpassword';
GRANT ALL PRIVILEGES ON DATABASE schneider_cfi TO dev;
\c schneider_cfi
CREATE EXTENSION vector;
EOF

# Verify
psql -U dev -d schneider_cfi -c "SELECT * FROM pg_extension WHERE extname = 'vector';"
```

#### Windows
```powershell
# Start PostgreSQL service (should auto-start)
# If not: Services -> PostgreSQL -> Start

# Open psql (SQL Shell)
# Default settings usually work, just enter postgres user password

# In psql:
CREATE DATABASE schneider_cfi;
CREATE EXTENSION vector;
```

### 3. Setup Backend

```bash
cd backend

# Copy environment file
cp .env.example .env

# Edit .env - set DATABASE_URL for local PostgreSQL:
# DATABASE_URL=postgresql://localhost:5432/schneider_cfi
# (or with user/pass: postgresql://dev:devpassword@localhost:5432/schneider_cfi)

# Add your API keys to .env:
# - GOOGLE_GENAI_API_KEY
# - OPENAI_API_KEY

# Create Python virtual environment with UV
uv venv

# Activate virtual environment
# macOS/Linux:
source .venv/bin/activate
# Windows:
.venv\Scripts\activate

# Install dependencies
uv pip install -r requirements.txt

# Create assets directory
mkdir -p assets/logs
```

### 4. Setup Frontend

```bash
# From project root
npm install
```

### 5. Run Application

#### Terminal 1: Backend
```bash
cd backend
source .venv/bin/activate  # Windows: .venv\Scripts\activate
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Terminal 2: Frontend
```bash
npm run dev
```

**Access:**
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

## Daily Usage

### Start PostgreSQL
```bash
# macOS
brew services start postgresql@16

# Linux
sudo systemctl start postgresql

# Windows - usually auto-starts
```

### Start Backend
```bash
cd backend
source .venv/bin/activate  # Windows: .venv\Scripts\activate
uvicorn app.main:app --reload
```

### Start Frontend
```bash
npm run dev
```

## Database Management

```bash
# Connect to database
psql schneider_cfi  # macOS/Linux
psql -U postgres -d schneider_cfi  # Windows

# Backup
pg_dump schneider_cfi > backup.sql

# Restore
psql schneider_cfi < backup.sql

# Reset database
dropdb schneider_cfi
createdb schneider_cfi
psql schneider_cfi -c "CREATE EXTENSION vector;"
```

## Troubleshooting

### PostgreSQL not starting (macOS)
```bash
# Check status
brew services list

# Restart
brew services restart postgresql@16

# Check logs
tail -f /opt/homebrew/var/log/postgres.log
```

### PostgreSQL connection refused
```bash
# Check if PostgreSQL is running
ps aux | grep postgres  # macOS/Linux

# Check port
lsof -i :5432  # macOS/Linux
netstat -ano | findstr :5432  # Windows

# Test connection
psql -U dev -d schneider_cfi -h localhost
```

### UV command not found
```bash
# Reload shell configuration
# macOS/Linux:
source ~/.bashrc  # or ~/.zshrc

# Windows: Restart PowerShell

# Or use full path
~/.cargo/bin/uv --version
```

### pgvector extension not found
```bash
# macOS - install pgvector
brew install pgvector

# Linux
sudo apt install postgresql-16-pgvector

# Then in psql:
CREATE EXTENSION vector;
```

### Python package installation issues
```bash
# Make sure virtual environment is activated
which python  # Should show .venv/bin/python

# Try installing with pip directly
pip install -r requirements.txt

# Or reinstall UV
curl -LsSf https://astral.sh/uv/install.sh | sh
```

## Updating Dependencies

```bash
# Backend
cd backend
source .venv/bin/activate
uv pip install -r requirements.txt

# Frontend
npm install
```

## Running Tests

```bash
# Backend tests
cd backend
source .venv/bin/activate
pytest

# Frontend tests (when implemented)
npm test
```

## When to Use Native Setup

**Good for:**
- Experienced developers comfortable with system dependencies
- Need to debug at system level
- Prefer native performance
- Already have PostgreSQL installed

**Not recommended for:**
- Windows users (use WSL2 + Docker instead)
- Teams needing consistent environments
- Production-like testing
- Quick onboarding

## Switching to Docker

If you started with native setup and want to switch:

1. Stop native services
2. Follow [`SETUP_DOCKER.md`](./SETUP_DOCKER.md)
3. Your `.env` file and database can be reused

## Next Steps

Once everything is running:
1. Test the current POC functionality
2. Review [`docs/NEXT_STEPS_FOR_PRODUCTION.md`](./NEXT_STEPS_FOR_PRODUCTION.md)
3. Start with Phase 0 tasks from the plan

