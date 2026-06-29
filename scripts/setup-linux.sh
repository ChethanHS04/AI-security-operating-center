#!/bin/bash

# ============================================
# AI-SOC Setup Script for Linux/WSL2
# ============================================

set -e

echo "🚀 AI-SOC Installation Script"
echo "================================"

# Check if running as root
if [ "$EUID" -eq 0 ]; then 
    echo "⚠️  Please do not run this script as root"
    exit 1
fi

# Color codes
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Check prerequisites
echo -e "${YELLOW}Checking prerequisites...${NC}"

check_command() {
    if command -v $1 &> /dev/null; then
        echo -e "${GREEN}✓${NC} $1 is installed"
        return 0
    else
        echo -e "${RED}✗${NC} $1 is NOT installed"
        return 1
    fi
}

MISSING_DEPS=0

check_command python3 || MISSING_DEPS=1
check_command pip3 || MISSING_DEPS=1
check_command docker || MISSING_DEPS=1
check_command docker-compose || MISSING_DEPS=1
check_command postgresql || MISSING_DEPS=1
check_command node || MISSING_DEPS=1
check_command npm || MISSING_DEPS=1

if [ $MISSING_DEPS -eq 1 ]; then
    echo -e "${YELLOW}Installing missing dependencies...${NC}"
    
    if [ -f /etc/os-release ]; then
        . /etc/os-release
        
        if [ "$ID" = "ubuntu" ] || [ "$ID" = "debian" ]; then
            sudo apt-get update
            sudo apt-get install -y python3-pip python3-venv postgresql docker.io docker-compose nodejs npm curl git
        elif [ "$ID" = "fedora" ] || [ "$ID" = "rhel" ]; then
            sudo dnf install -y python3-pip postgresql docker docker-compose nodejs npm curl git
        fi
    fi
fi

# Create project directories
echo -e "${YELLOW}Creating project structure...${NC}"
mkdir -p ai-soc/{backend,frontend,ai-models,docker,config,scripts,docs}

# Setup Python environment
echo -e "${YELLOW}Setting up Python backend...${NC}"
cd backend
python3 -m venv venv
source venv/bin/activate
pip install --upgrade pip setuptools wheel
echo "Installing Python dependencies (will be done after requirements.txt creation)"
cd ..

# Setup Node environment
echo -e "${YELLOW}Setting up Node.js frontend...${NC}"
cd frontend
npm init -y
npm install react react-dom react-router-dom axios recharts tailwindcss
echo -e "${GREEN}✓${NC} Frontend dependencies installed"
cd ..

# Create env file
echo -e "${YELLOW}Creating .env file...${NC}"
cp .env.example .env
echo -e "${GREEN}✓${NC} .env file created (UPDATE with your credentials)"

# Create directories
echo -e "${YELLOW}Creating necessary directories...${NC}"
mkdir -p {backend/logs,ai-models/data/{training,models},docker/volumes}

# Build Docker images
echo -e "${YELLOW}Building Docker images...${NC}"
docker-compose -f docker/docker-compose.yml build

# Initialize database
echo -e "${YELLOW}Initializing database...${NC}"
docker-compose -f docker/docker-compose.yml up -d postgres
sleep 10  # Wait for PostgreSQL to start
docker-compose exec postgres psql -U ai_soc_user -d ai_soc -f ../../database/schema.sql || true

echo -e "${GREEN}================================${NC}"
echo -e "${GREEN}✓ AI-SOC Setup Complete!${NC}"
echo -e "${GREEN}================================${NC}"
echo ""
echo "Next steps:"
echo "1. Update .env with your credentials"
echo "2. Start services: docker-compose -f docker/docker-compose.yml up -d"
echo "3. Access dashboard: http://localhost:3000"
echo "4. API: http://localhost:8000/docs"
echo ""
