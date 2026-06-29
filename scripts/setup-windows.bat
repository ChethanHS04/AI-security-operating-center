@echo off
REM ============================================
REM AI-SOC Setup Script for Windows
REM ============================================

setlocal enabledelayedexpansion
set GREEN=[92m
set RED=[91m
set YELLOW=[93m
set NC=[0m

echo %GREEN%AI-SOC Installation Script%NC%
echo ================================

REM Check for required commands
echo %YELLOW%Checking prerequisites...%NC%

where python >nul 2>nul
if %errorlevel% neq 0 (
    echo %RED%Error: Python not found. Please install Python 3.10+%NC%
    exit /b 1
)
echo %GREEN%✓ Python is installed%NC%

where docker >nul 2>nul
if %errorlevel% neq 0 (
    echo %RED%Error: Docker not found. Please install Docker Desktop%NC%
    exit /b 1
)
echo %GREEN%✓ Docker is installed%NC%

where node >nul 2>nul
if %errorlevel% neq 0 (
    echo %RED%Error: Node.js not found. Please install Node.js 16+%NC%
    exit /b 1
)
echo %GREEN%✓ Node.js is installed%NC%

REM Create directories
echo %YELLOW%Creating project structure...%NC%
if not exist backend mkdir backend
if not exist frontend mkdir frontend
if not exist ai-models mkdir ai-models
if not exist docker mkdir docker
if not exist scripts mkdir scripts
if not exist config mkdir config
if not exist docs mkdir docs

REM Setup Python environment
echo %YELLOW%Setting up Python backend...%NC%
cd backend
python -m venv venv
call venv\Scripts\activate.bat
python -m pip install --upgrade pip setuptools wheel
echo Backend virtual environment created
cd ..

REM Setup Node environment
echo %YELLOW%Setting up Node.js frontend...%NC%
cd frontend
call npm init -y
call npm install react react-dom react-router-dom axios recharts tailwindcss
echo %GREEN%✓ Frontend dependencies installed%NC%
cd ..

REM Copy env file
echo %YELLOW%Creating .env file...%NC%
if not exist .env (
    copy .env.example .env
    echo %GREEN%✓ .env file created%NC%
    echo Update .env with your credentials
) else (
    echo %YELLOW%.env file already exists%NC%
)

REM Create additional directories
echo %YELLOW%Creating necessary directories...%NC%
if not exist backend\logs mkdir backend\logs
if not exist ai-models\data\training mkdir ai-models\data\training
if not exist ai-models\data\models mkdir ai-models\data\models
if not exist docker\volumes mkdir docker\volumes

echo %GREEN%================================%NC%
echo %GREEN%✓ AI-SOC Setup Complete!%NC%
echo %GREEN%================================%NC%
echo.
echo Next steps:
echo 1. Update .env with your credentials
echo 2. Start services: docker-compose -f docker/docker-compose.yml up -d
echo 3. Access dashboard: http://localhost:3000
echo 4. API Documentation: http://localhost:8000/docs
echo.
pause
