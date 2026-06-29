# ============================================
# QUICK START GUIDE
# ============================================

## System Requirements

### Minimum
- CPU: 4 cores
- RAM: 8 GB
- Storage: 100 GB
- Network: 1 Gbps

### Recommended (Production)
- CPU: 8+ cores
- RAM: 32+ GB
- Storage: 500+ GB SSD
- Network: 10 Gbps

---

## Installation Steps

### 1. Windows Setup (Development)

#### Prerequisites
- Windows 10/11
- Docker Desktop for Windows
- Python 3.10+
- Node.js 16+
- Git

#### Installation
```bash
# Clone repository
git clone https://github.com/your-org/ai-soc.git
cd ai-soc

# Run setup script
.\scripts\setup-windows.bat

# Configure environment
copy .env.example .env
# Edit .env with your settings

# Start services
docker-compose -f docker/docker-compose.yml up -d

# Access services
# Dashboard: http://localhost:3000
# API: http://localhost:8000
# API Docs: http://localhost:8000/docs
```

---

### 2. Linux/WSL2 Setup

#### Prerequisites
```bash
# Ubuntu/Debian
sudo apt-get update
sudo apt-get install -y \
    python3-pip \
    docker.io \
    docker-compose \
    nodejs \
    npm \
    git \
    postgresql-client \
    curl

# Fedora/RHEL
sudo dnf install -y \
    python3-pip \
    docker \
    docker-compose \
    nodejs \
    npm \
    git \
    postgresql \
    curl
```

#### Installation
```bash
# Clone repository
git clone https://github.com/your-org/ai-soc.git
cd ai-soc

# Run setup script
bash scripts/setup-linux.sh

# Configure environment
cp .env.example .env
# Edit .env with your settings

# Start services
docker-compose -f docker/docker-compose.yml up -d

# Access services (same as Windows)
```

---

### 3. Docker Setup (Production-Ready)

```bash
# Build images
docker-compose -f docker/docker-compose.yml build

# Start all services
docker-compose -f docker/docker-compose.yml up -d

# Check status
docker-compose -f docker/docker-compose.yml ps

# View logs
docker-compose -f docker/docker-compose.yml logs -f backend

# Stop services
docker-compose -f docker/docker-compose.yml down

# Cleanup (remove volumes)
docker-compose -f docker/docker-compose.yml down -v
```

---

### 4. Manual Backend Setup

```bash
# Navigate to backend
cd backend

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run migrations
alembic upgrade head

# Start server
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

---

### 5. Manual Frontend Setup

```bash
# Navigate to frontend
cd frontend

# Install dependencies
npm install

# Start development server
npm start

# Build for production
npm run build
```

---

## Configuration

### Environment Variables (.env)

```bash
# Backend
BACKEND_HOST=0.0.0.0
BACKEND_PORT=8000
BACKEND_ENV=production
DATABASE_URL=postgresql://user:pass@localhost:5432/ai_soc

# Frontend
REACT_APP_API_URL=http://localhost:8000/api/v1

# Cloud Services
CLOUDFLARE_API_TOKEN=your_token
AWS_ACCESS_KEY_ID=your_key
AWS_SECRET_ACCESS_KEY=your_secret
```

---

## Database Setup

### PostgreSQL Initialization

```sql
-- Create database
createdb ai_soc

-- Run schema
psql -U postgres -d ai_soc -f database/schema.sql

-- Create user
createuser -P ai_soc_user
```

### MongoDB Initialization

```javascript
// Connect to MongoDB
mongosh

// Create database
use ai_soc

// Create collections
db.createCollection("logs")
db.createCollection("metrics")
db.createCollection("anomalies")
```

---

## Verification

### Check Services

```bash
# Backend health
curl http://localhost:8000/health

# Frontend
open http://localhost:3000

# API Documentation
open http://localhost:8000/docs

# PostgreSQL
psql -U ai_soc_user -d ai_soc -c "SELECT 1;"

# MongoDB
mongosh --eval "db.adminCommand('ping')"

# Redis
redis-cli ping
```

---

## Initial Data

### Create Default User

```bash
# Via API
curl -X POST http://localhost:8000/api/v1/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@example.com",
    "username": "admin",
    "password": "secure_password",
    "full_name": "Administrator"
  }'
```

### Load Sample Data

```bash
# Python script
python scripts/init-data.py

# SQL script
psql -U ai_soc_user -d ai_soc -f database/sample_data.sql
```

---

## Common Issues

### Issue: Port Already in Use

```bash
# Find process using port
lsof -i :8000  # Linux/Mac
netstat -ano | findstr :8000  # Windows

# Kill process
kill -9 <PID>  # Linux/Mac
taskkill /PID <PID> /F  # Windows
```

### Issue: Database Connection Failed

```bash
# Check PostgreSQL
sudo systemctl status postgresql  # Linux

# Or restart container
docker-compose -f docker/docker-compose.yml restart postgres
```

### Issue: Docker Permission Denied

```bash
# Add user to docker group (Linux)
sudo usermod -aG docker $USER
sudo newgrp docker
```

---

## Next Steps

1. ✅ Complete installation
2. ✅ Verify all services running
3. ⏭️  Configure cloud integrations
4. ⏭️  Train ML models
5. ⏭️  Set up alerts
6. ⏭️  Deploy to production

---

## Support

- Documentation: `./docs/`
- Issues: GitHub Issues
- Slack: #ai-soc-support
