@echo off
REM AI-SOC Complete Startup Script
REM Starts Backend, Frontend, and Populates Demo Data

echo.
echo ╔════════════════════════════════════════════════════════════════╗
echo ║   🚀 AI-SOC COMPLETE SYSTEM STARTUP                          ║
echo ║   Starting all components...                                  ║
echo ╚════════════════════════════════════════════════════════════════╝
echo.

echo [1/3] Starting Backend API...
start "AI-SOC Backend" cmd /k "cd /d d:\AI-SOC && python start_backend.py"
timeout /t 5

echo [2/3] Starting Frontend...
start "AI-SOC Frontend" cmd /k "cd /d d:\AI-SOC\frontend && npm run dev"
timeout /t 5

echo [3/3] Populating Demo Data...
python d:\AI-SOC\quick_populate.py

echo.
echo ╔════════════════════════════════════════════════════════════════╗
echo ║   ✅ AI-SOC STARTUP COMPLETE                                 ║
echo ╚════════════════════════════════════════════════════════════════╝
echo.
echo 📍 Dashboard:  http://localhost:3001
echo 📍 Backend:    http://localhost:8000
echo 📍 API Docs:   http://localhost:8000/docs
echo.
echo 🔑 Demo Credentials:
echo    Username: admin
echo    Password: admin
echo.
echo Refreshing dashboard in 3 seconds...
timeout /t 3
start http://localhost:3001

echo.
pause
