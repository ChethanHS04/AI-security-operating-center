# AI-SOC: Cloud-Based Intelligent Incident Response System

## 📋 Project Overview

AI-SOC is an enterprise-grade, cloud-native Security Operations Center (SOC) platform that combines AI/ML capabilities with cloud security integrations to provide intelligent threat detection, response, and prevention.

### Core Components

- **Log Ingestion**: API + Agent-based log collection
- **Real-time Monitoring**: Live threat detection & analysis
- **AI Anomaly Detection**: ML-based behavior analysis
- **VPN/Tor Detection**: Network pattern recognition
- **Threat Scoring Engine**: Risk quantification
- **Auto-Block System**: Cloudflare + AWS WAF + iptables integration
- **Interactive Dashboard**: AI-powered SOC interface
- **Incident Alerting**: Email/SMS/Webhooks
- **Adaptive MFA**: Risk-based authentication
- **Zero Trust Access**: Policy enforcement
- **User Behavior Analytics**: UBA engine
- **Automated Playbooks**: Response automation

## 📁 Project Structure

```
AI-SOC/
├── backend/                     # FastAPI Backend
│   ├── app/
│   │   ├── api/
│   │   │   └── routes/          # API endpoints
│   │   ├── models/              # SQLAlchemy models
│   │   ├── schemas/             # Pydantic schemas
│   │   ├── services/            # Business logic
│   │   ├── core/                # Core config & security
│   │   ├── database/            # DB initialization
│   │   └── utils/               # Utilities
│   ├── tests/                   # Unit/Integration tests
│   └── logs/                    # Application logs
│
├── frontend/                    # React Dashboard
│   ├── src/
│   │   ├── components/          # React components
│   │   ├── pages/               # Page components
│   │   ├── hooks/               # Custom hooks
│   │   ├── services/            # API services
│   │   ├── store/               # Redux store
│   │   └── styles/              # CSS/TailwindCSS
│   ├── public/                  # Static assets
│   └── package.json             # Dependencies
│
├── ai-models/                   # ML/AI Models
│   ├── anomaly_detection/       # Isolation Forest, LSTM
│   ├── vpn_tor_detection/       # Classification models
│   ├── threat_scoring/          # Risk scoring logic
│   ├── behavior_analytics/      # UBA models
│   └── data/
│       ├── training/            # Training datasets
│       └── models/              # Trained model artifacts
│
├── cloud-integrations/          # Cloud Adapters
│   ├── cloudflare/              # Cloudflare API
│   ├── aws/                     # AWS WAF API
│   └── firewall/                # iptables wrapper
│
├── agents/                      # Background Agents
│   ├── log-ingestion/           # Log collection agent
│   ├── monitoring/              # Real-time monitoring
│   ├── alerting/                # Alert dispatcher
│   └── playbooks/               # Playbook executor
│
├── scripts/                     # Setup/Deployment scripts
├── docker/                      # Docker configurations
├── config/                      # Configuration files
├── database/                    # DB schemas & migrations
├── docs/                        # Documentation
│   ├── api/                     # API specs
│   ├── architecture/            # Architecture diagrams
│   └── deployment/              # Deployment guides
│
└── .env.example                 # Environment template

```

## 🚀 Quick Start

### Prerequisites

- Python 3.10+
- Node.js 16+
- PostgreSQL 13+
- MongoDB 5+
- Docker & Docker Compose
- Git

### Setup

1. **Clone repository**
   ```bash
   cd d:\AI-SOC
   ```

2. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your credentials
   ```

3. **Backend setup**
   ```bash
   cd backend
   python -m venv venv
   venv\Scripts\activate  # Windows
   pip install -r requirements.txt
   python main.py
   ```

4. **Frontend setup**
   ```bash
   cd frontend
   npm install
   npm start
   ```

5. **Docker deployment**
   ```bash
   docker-compose -f docker/docker-compose.yml up -d
   ```

## 📚 Documentation

- [API Documentation](./docs/api/README.md)
- [Architecture Overview](./docs/architecture/README.md)
- [Deployment Guide](./docs/deployment/README.md)
- [Security Policies](./docs/SECURITY.md)

## 🔐 Security Features

- ✅ JWT Authentication
- ✅ Role-Based Access Control (RBAC)
- ✅ Adaptive MFA
- ✅ Zero Trust Network Access
- ✅ End-to-End Encryption
- ✅ API Rate Limiting
- ✅ SQL Injection Prevention
- ✅ XSS Protection
- ✅ CSRF Tokens

## 📊 Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | FastAPI, Python 3.10+ |
| Frontend | React 18, TailwindCSS |
| Database | PostgreSQL, MongoDB |
| Cache | Redis |
| ML/AI | TensorFlow, Scikit-learn, XGBoost |
| Cloud | AWS, Cloudflare |
| Containerization | Docker, Docker Compose |
| CI/CD | GitHub Actions |

## 🎯 Next Steps

1. Start with **Backend Setup** (FastAPI + Database)
2. Build **AI Models** (Anomaly Detection)
3. Create **Frontend Dashboard** (React)
4. Integrate **Cloud Services** (Cloudflare + AWS)
5. Deploy with **Docker**

## 📝 License

Proprietary - All rights reserved

## 👤 Author

AI Senior Architect + Security Engineer + Cloud Engineer + Full-Stack Mentor

---

**Questions?** Review the docs or ask for clarification.
