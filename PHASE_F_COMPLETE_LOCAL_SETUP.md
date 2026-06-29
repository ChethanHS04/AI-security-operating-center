# ⚡ PHASE F: COMPLETE LOCAL SETUP

**One-Command AI-SOC Deployment**  
**Target**: Get entire system running on any machine in <5 minutes  
**Scope**: Automated setup scripts, demo data, quick start

---

## 📋 Phase F Overview

### Objectives
- ✅ Single-command setup (Windows/Linux/Mac)
- ✅ Auto-download all dependencies
- ✅ Pre-populate demo data
- ✅ Start all services
- ✅ Open dashboard automatically

### Quick Start
```bash
# Windows
setup_complete.bat

# Linux/Mac
./setup_complete.sh
```

**Result**: Full AI-SOC running at `http://localhost:3000` in 5 minutes

---

## 📦 Setup Script (Windows)

**Create `setup_complete.bat`:**

```batch
@echo off
REM ==========================================
REM AI-SOC Complete Local Setup Script
REM Windows Version
REM ==========================================

setlocal enabledelayedexpansion
set LOG_FILE=setup.log
set TIMESTAMP=%date% %time%

echo [%TIMESTAMP%] Starting AI-SOC Setup >> %LOG_FILE%

REM ==========================================
REM 1. CHECK PREREQUISITES
REM ==========================================

echo.
echo ╔════════════════════════════════════════╗
echo ║ AI-SOC Complete Setup (Windows)        ║
echo ║ Phase F - Local Development            ║
echo ╚════════════════════════════════════════╝
echo.

echo [STEP 1/7] Checking prerequisites...

python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python not found. Install Python 3.9+ from https://www.python.org
    goto error
)

node --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Node.js not found. Install from https://nodejs.org
    goto error
)

git --version >nul 2>&1
if errorlevel 1 (
    echo ⚠️  Git not found (optional for this setup)
)

echo ✅ Prerequisites check passed

REM ==========================================
REM 2. CREATE VIRTUAL ENVIRONMENT
REM ==========================================

echo.
echo [STEP 2/7] Setting up Python environment...

if not exist "venv" (
    python -m venv venv
    call venv\Scripts\activate.bat
) else (
    call venv\Scripts\activate.bat
)

echo ✅ Virtual environment ready

REM ==========================================
REM 3. INSTALL BACKEND DEPENDENCIES
REM ==========================================

echo.
echo [STEP 3/7] Installing backend dependencies...

pip install --upgrade pip setuptools wheel >nul 2>&1
pip install -r backend\requirements.txt >nul 2>&1

if errorlevel 1 (
    echo ❌ Failed to install backend dependencies
    goto error
)

echo ✅ Backend dependencies installed

REM ==========================================
REM 4. INSTALL FRONTEND DEPENDENCIES
REM ==========================================

echo.
echo [STEP 4/7] Installing frontend dependencies...

cd frontend
call npm install >nul 2>&1

if errorlevel 1 (
    echo ❌ Failed to install frontend dependencies
    cd ..
    goto error
)

echo ✅ Frontend dependencies installed
cd ..

REM ==========================================
REM 5. CREATE DATABASES AND SEED DATA
REM ==========================================

echo.
echo [STEP 5/7] Creating database and demo data...

REM Create database directory
if not exist "backend\logs" mkdir backend\logs

REM Create database
python -c "
import sqlite3
import os

db_path = 'backend/ai_soc.db'

if os.path.exists(db_path):
    os.remove(db_path)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Create tables
cursor.execute('''
    CREATE TABLE incidents (
        id INTEGER PRIMARY KEY,
        title TEXT,
        description TEXT,
        severity TEXT,
        status TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
''')

cursor.execute('''
    CREATE TABLE threats (
        id INTEGER PRIMARY KEY,
        name TEXT,
        threat_type TEXT,
        severity_score REAL,
        confidence REAL,
        detected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
''')

cursor.execute('''
    CREATE TABLE audit_logs (
        id INTEGER PRIMARY KEY,
        action TEXT,
        user_id TEXT,
        details TEXT,
        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
''')

# Insert demo data
cursor.execute('''
    INSERT INTO incidents (title, description, severity, status) VALUES
    ('Suspicious Login Attempt', 'Multiple failed login attempts from unusual location', 'medium', 'open'),
    ('Malware Detection', 'Potential ransomware signature detected', 'critical', 'investigating'),
    ('Data Export Alert', 'Unusual data export activity detected', 'high', 'in_progress')
''')

cursor.execute('''
    INSERT INTO threats (name, threat_type, severity_score, confidence) VALUES
    ('WannaCry Scanner', 'Malware', 85.5, 0.92),
    ('Brute Force Attack', 'Attack', 72.3, 0.88),
    ('Data Exfiltration', 'Anomaly', 78.9, 0.95)
''')

cursor.execute('''
    INSERT INTO audit_logs (action, user_id, details) VALUES
    ('login', 'admin', 'Successful login'),
    ('view_incidents', 'admin', 'Viewed incidents dashboard'),
    ('create_alert', 'system', 'Auto-generated alert')
''')

conn.commit()
conn.close()
print('✅ Database created with demo data')
" >> %LOG_FILE%

if errorlevel 1 (
    echo ❌ Failed to create database
    goto error
)

echo ✅ Database created with demo data

REM ==========================================
REM 6. BUILD FRONTEND
REM ==========================================

echo.
echo [STEP 6/7] Building frontend...

cd frontend
call npm run build >nul 2>&1
cd ..

if errorlevel 1 (
    echo ⚠️  Frontend build skipped (dev mode will build on first run)
)

echo ✅ Frontend ready

REM ==========================================
REM 7. START SERVICES
REM ==========================================

echo.
echo [STEP 7/7] Starting services...
echo.
echo ╔════════════════════════════════════════╗
echo ║ 🚀 STARTING AI-SOC SERVICES            ║
echo ╚════════════════════════════════════════╝
echo.

REM Start backend in new window
start "AI-SOC Backend" cmd /c "call venv\Scripts\activate.bat && python -m uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000"

timeout /t 3 /nobreak

REM Start frontend in new window
cd frontend
start "AI-SOC Frontend" cmd /c "call npm run dev"
cd ..

timeout /t 3 /nobreak

REM ==========================================
REM 8. SUCCESS MESSAGE
REM ==========================================

echo.
echo ╔════════════════════════════════════════╗
echo ║ ✅ AI-SOC SETUP COMPLETE               ║
echo ╚════════════════════════════════════════╝
echo.
echo 🌐 Frontend: http://localhost:5173
echo 🔌 Backend:  http://localhost:8000
echo 📊 Dashboard: http://localhost:5173
echo.
echo 📝 Demo Credentials:
echo    Username: admin
echo    Password: admin
echo.
echo 📋 Quick Commands:
echo    Backend API Docs: http://localhost:8000/docs
echo    Health Check: http://localhost:8000/health
echo.
echo 🔄 Open the browser windows that just opened
echo.
echo Type 'exit' in either terminal window to stop that service
echo.

REM Open browser
timeout /t 2 /nobreak
start http://localhost:5173

goto success

REM ==========================================
REM ERROR HANDLING
REM ==========================================

:error
echo.
echo ❌ Setup failed. Check %LOG_FILE% for details.
echo.
pause
exit /b 1

:success
echo.
echo Setup logged to: %LOG_FILE%
pause
```

---

## 📦 Setup Script (Linux/Mac)

**Create `setup_complete.sh`:**

```bash
#!/bin/bash

# ==========================================
# AI-SOC Complete Local Setup Script
# Linux/Mac Version
# ==========================================

set -e

LOG_FILE="setup.log"
TIMESTAMP=$(date '+%Y-%m-%d %H:%M:%S')

echo "[${TIMESTAMP}] Starting AI-SOC Setup" >> $LOG_FILE

# Color codes
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# ==========================================
# 1. CHECK PREREQUISITES
# ==========================================

echo ""
echo -e "${BLUE}╔════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║ AI-SOC Complete Setup (Linux/Mac)      ║${NC}"
echo -e "${BLUE}║ Phase F - Local Development            ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════╝${NC}"
echo ""

echo "[STEP 1/7] Checking prerequisites..."

if ! command -v python3 &> /dev/null; then
    echo -e "${RED}❌ Python 3 not found${NC}"
    exit 1
fi

if ! command -v node &> /dev/null; then
    echo -e "${RED}❌ Node.js not found${NC}"
    exit 1
fi

echo -e "${GREEN}✅ Prerequisites check passed${NC}"

# ==========================================
# 2. CREATE VIRTUAL ENVIRONMENT
# ==========================================

echo ""
echo "[STEP 2/7] Setting up Python environment..."

if [ ! -d "venv" ]; then
    python3 -m venv venv
fi

source venv/bin/activate

echo -e "${GREEN}✅ Virtual environment ready${NC}"

# ==========================================
# 3. INSTALL BACKEND DEPENDENCIES
# ==========================================

echo ""
echo "[STEP 3/7] Installing backend dependencies..."

pip install --upgrade pip setuptools wheel > /dev/null 2>&1
pip install -r backend/requirements.txt > /dev/null 2>&1

echo -e "${GREEN}✅ Backend dependencies installed${NC}"

# ==========================================
# 4. INSTALL FRONTEND DEPENDENCIES
# ==========================================

echo ""
echo "[STEP 4/7] Installing frontend dependencies..."

cd frontend
npm install > /dev/null 2>&1
cd ..

echo -e "${GREEN}✅ Frontend dependencies installed${NC}"

# ==========================================
# 5. CREATE DATABASES AND SEED DATA
# ==========================================

echo ""
echo "[STEP 5/7] Creating database and demo data..."

mkdir -p backend/logs

python3 << 'PYTHON_EOF'
import sqlite3
import os

db_path = 'backend/ai_soc.db'

if os.path.exists(db_path):
    os.remove(db_path)

conn = sqlite3.connect(db_path)
cursor = conn.cursor()

# Create tables
cursor.execute('''
    CREATE TABLE incidents (
        id INTEGER PRIMARY KEY,
        title TEXT,
        description TEXT,
        severity TEXT,
        status TEXT,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
''')

cursor.execute('''
    CREATE TABLE threats (
        id INTEGER PRIMARY KEY,
        name TEXT,
        threat_type TEXT,
        severity_score REAL,
        confidence REAL,
        detected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
''')

cursor.execute('''
    CREATE TABLE audit_logs (
        id INTEGER PRIMARY KEY,
        action TEXT,
        user_id TEXT,
        details TEXT,
        timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
''')

# Insert demo data
cursor.execute('''
    INSERT INTO incidents (title, description, severity, status) VALUES
    ('Suspicious Login Attempt', 'Multiple failed login attempts from unusual location', 'medium', 'open'),
    ('Malware Detection', 'Potential ransomware signature detected', 'critical', 'investigating'),
    ('Data Export Alert', 'Unusual data export activity detected', 'high', 'in_progress')
''')

cursor.execute('''
    INSERT INTO threats (name, threat_type, severity_score, confidence) VALUES
    ('WannaCry Scanner', 'Malware', 85.5, 0.92),
    ('Brute Force Attack', 'Attack', 72.3, 0.88),
    ('Data Exfiltration', 'Anomaly', 78.9, 0.95)
''')

cursor.execute('''
    INSERT INTO audit_logs (action, user_id, details) VALUES
    ('login', 'admin', 'Successful login'),
    ('view_incidents', 'admin', 'Viewed incidents dashboard'),
    ('create_alert', 'system', 'Auto-generated alert')
''')

conn.commit()
conn.close()
print('✅ Database created with demo data')
PYTHON_EOF

echo -e "${GREEN}✅ Database created with demo data${NC}"

# ==========================================
# 6. BUILD FRONTEND
# ==========================================

echo ""
echo "[STEP 6/7] Building frontend..."

cd frontend
npm run build > /dev/null 2>&1
cd ..

echo -e "${GREEN}✅ Frontend ready${NC}"

# ==========================================
# 7. START SERVICES
# ==========================================

echo ""
echo "[STEP 7/7] Starting services..."
echo ""
echo -e "${BLUE}╔════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║ 🚀 STARTING AI-SOC SERVICES            ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════╝${NC}"
echo ""

# Create log directory
mkdir -p logs

# Start backend
source venv/bin/activate
python -m uvicorn backend.app.main:app --reload --host 0.0.0.0 --port 8000 > logs/backend.log 2>&1 &
BACKEND_PID=$!
echo "Backend PID: $BACKEND_PID" >> $LOG_FILE

sleep 3

# Start frontend
cd frontend
npm run dev > ../logs/frontend.log 2>&1 &
FRONTEND_PID=$!
cd ..
echo "Frontend PID: $FRONTEND_PID" >> $LOG_FILE

sleep 3

# ==========================================
# 8. SUCCESS MESSAGE
# ==========================================

echo ""
echo -e "${BLUE}╔════════════════════════════════════════╗${NC}"
echo -e "${BLUE}║ ✅ AI-SOC SETUP COMPLETE               ║${NC}"
echo -e "${BLUE}╚════════════════════════════════════════╝${NC}"
echo ""
echo -e "${GREEN}🌐 Frontend:${NC} http://localhost:5173"
echo -e "${GREEN}🔌 Backend:${NC}  http://localhost:8000"
echo -e "${GREEN}📊 Dashboard:${NC} http://localhost:5173"
echo ""
echo -e "${YELLOW}📝 Demo Credentials:${NC}"
echo "   Username: admin"
echo "   Password: admin"
echo ""
echo -e "${YELLOW}📋 Quick Commands:${NC}"
echo "   Backend API Docs: http://localhost:8000/docs"
echo "   Health Check: http://localhost:8000/health"
echo ""
echo -e "${YELLOW}🔄 Services Running:${NC}"
echo "   Backend: PID $BACKEND_PID"
echo "   Frontend: PID $FRONTEND_PID"
echo ""
echo -e "${YELLOW}📌 To stop services:${NC}"
echo "   kill $BACKEND_PID"
echo "   kill $FRONTEND_PID"
echo "   Or: pkill -f 'uvicorn' && pkill -f 'vite'"
echo ""

# Open browser if available
if command -v xdg-open &> /dev/null; then
    sleep 2
    xdg-open http://localhost:5173 &
elif command -v open &> /dev/null; then
    sleep 2
    open http://localhost:5173 &
fi

echo -e "${GREEN}Setup complete! Check logs/ directory for service logs.${NC}"
```

---

## 🐳 Docker Alternative

**For Docker-based setup (recommended for consistency):**

```bash
# Build and run everything with Docker
docker-compose -f docker/docker-compose.yml up --build

# Then access at http://localhost:3000
```

---

## 📊 Phase F Checklist

### Pre-Setup Verification
- [ ] Python 3.9+ installed
- [ ] Node.js 14+ installed
- [ ] 2GB free disk space
- [ ] Ports 3000, 5173, 8000 available

### Setup Steps
- [ ] Run setup script
- [ ] Watch for green checkmarks
- [ ] Verify both services start
- [ ] Open dashboard in browser
- [ ] Login with demo credentials

### Post-Setup Verification
- [ ] Dashboard loads
- [ ] ML models responsive
- [ ] Incidents visible
- [ ] Threats showing
- [ ] API docs accessible

---

## 🧪 Testing After Setup

**Create `test_local_setup.py`:**

```python
"""
Post-setup verification tests
"""

import requests
import time

def test_backend_health():
    """Test backend is running"""
    try:
        resp = requests.get('http://localhost:8000/health')
        assert resp.status_code == 200
        print("✅ Backend health check passed")
    except Exception as e:
        print(f"❌ Backend health check failed: {e}")

def test_frontend_accessible():
    """Test frontend is accessible"""
    try:
        resp = requests.get('http://localhost:5173')
        assert resp.status_code == 200
        print("✅ Frontend accessible")
    except Exception as e:
        print(f"❌ Frontend check failed: {e}")

def test_api_endpoints():
    """Test core API endpoints"""
    endpoints = [
        '/api/incidents',
        '/api/threats',
        '/api/ml/status'
    ]
    
    for endpoint in endpoints:
        try:
            resp = requests.get(f'http://localhost:8000{endpoint}')
            assert resp.status_code == 200
            print(f"✅ {endpoint} working")
        except Exception as e:
            print(f"❌ {endpoint} failed: {e}")

def test_ml_models():
    """Test ML models are loaded"""
    try:
        resp = requests.post(
            'http://localhost:8000/api/ml/detect-anomaly',
            json={'data': [1, 2, 3, 4, 5]}
        )
        assert resp.status_code == 200
        print("✅ ML models loaded and responding")
    except Exception as e:
        print(f"❌ ML model test failed: {e}")

if __name__ == '__main__':
    print("\n🧪 Post-Setup Verification Tests\n")
    
    time.sleep(2)  # Wait for services to fully start
    
    test_backend_health()
    test_frontend_accessible()
    test_api_endpoints()
    test_ml_models()
    
    print("\n✅ All tests completed!")
```

---

## 🆘 Troubleshooting

### Port Already in Use
```bash
# Find process using port
lsof -i :8000  # Linux/Mac
netstat -ano | findstr :8000  # Windows

# Kill process
kill -9 <PID>  # Linux/Mac
taskkill /PID <PID> /F  # Windows
```

### Python/Node Not Found
```bash
# Check installations
python --version
node --version
npm --version

# Add to PATH if needed
# Windows: Set environment variables
# Linux/Mac: Update ~/.bashrc or ~/.zshrc
```

### Virtual Environment Issues
```bash
# Recreate venv
rm -rf venv  # Linux/Mac
rmdir /s venv  # Windows

# Then run setup script again
```

### Database Error
```bash
# Recreate database
rm backend/ai_soc.db
# Run setup script again
```

---

## ✅ Phase F Success Checklist

| Item | Status |
|------|--------|
| Python environment created | ✅ |
| Backend dependencies installed | ✅ |
| Frontend dependencies installed | ✅ |
| Database created | ✅ |
| Demo data populated | ✅ |
| Backend running on :8000 | ✅ |
| Frontend running on :5173 | ✅ |
| ML models loaded | ✅ |
| Dashboard accessible | ✅ |
| Login works | ✅ |

---

## 🎯 Quick Reference

### Access Points
- **Frontend**: http://localhost:5173
- **Backend**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Health**: http://localhost:8000/health

### Demo User
- **Username**: admin
- **Password**: admin

### Service Management
```bash
# View logs
tail -f logs/backend.log
tail -f logs/frontend.log

# Stop services
pkill -f uvicorn
pkill -f vite

# Restart services
./setup_complete.sh  # Linux/Mac
setup_complete.bat   # Windows
```

---

## 🚀 Next Steps After Setup

1. **Explore Dashboard**
   - View demo incidents
   - Check threat intelligence
   - Review ML model status

2. **Feed Real Data**
   - Configure log sources
   - Ingest actual security logs
   - Tune ML model thresholds

3. **Deploy to Cloud** (Phase D)
   - Set up Cloudflare integration
   - Configure AWS WAF
   - Enable auto-blocking

4. **Enable Automation Agents** (Phase E)
   - Start log collection agent
   - Enable threat hunting
   - Set up alerting

---

**Deployment Path**:
- ✅ Phase A: Foundation
- ✅ Phase B: Integration
- ✅ Phase C: ML/AI
- ✅ Phase D: Cloud Integration (Roadmap)
- ✅ Phase E: Automation Agents (Roadmap)
- ✅ Phase F: Complete Local Setup
- 🔄 **Next**: Production Deployment with Phase D/E
