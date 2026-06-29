# Folder Structure Visualization

```
AI-SOC/
│
├── backend/                          # FastAPI Backend
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                  # Entry point
│   │   ├── api/
│   │   │   ├── __init__.py
│   │   │   └── routes/              # API route modules
│   │   │       ├── __init__.py
│   │   │       ├── auth.py
│   │   │       ├── logs.py
│   │   │       ├── incidents.py
│   │   │       ├── threats.py
│   │   │       ├── blocking.py
│   │   │       ├── alerts.py
│   │   │       ├── dashboard.py
│   │   │       └── users.py
│   │   ├── models/                  # SQLAlchemy models
│   │   │   ├── __init__.py
│   │   │   ├── user.py
│   │   │   ├── log.py
│   │   │   ├── incident.py
│   │   │   ├── threat.py
│   │   │   ├── alert.py
│   │   │   └── block.py
│   │   ├── schemas/
│   │   │   ├── __init__.py
│   │   │   └── schemas.py           # Pydantic models
│   │   ├── services/                # Business logic
│   │   │   ├── __init__.py
│   │   │   ├── log_service.py
│   │   │   ├── incident_service.py
│   │   │   ├── threat_service.py
│   │   │   ├── blocking_service.py
│   │   │   ├── auth_service.py
│   │   │   └── alert_service.py
│   │   ├── core/                    # Configuration & security
│   │   │   ├── __init__.py
│   │   │   ├── config.py
│   │   │   ├── security.py
│   │   │   └── constants.py
│   │   ├── database/                # DB setup
│   │   │   ├── __init__.py
│   │   │   └── db.py
│   │   └── utils/                   # Utility functions
│   │       ├── __init__.py
│   │       ├── logger.py
│   │       ├── validators.py
│   │       ├── helpers.py
│   │       └── email_sender.py
│   ├── tests/
│   │   ├── __init__.py
│   │   ├── test_auth.py
│   │   ├── test_logs.py
│   │   ├── test_incidents.py
│   │   └── conftest.py
│   ├── logs/                        # Application logs
│   ├── requirements.txt
│   └── .gitignore
│
├── frontend/                         # React Dashboard
│   ├── src/
│   │   ├── index.jsx
│   │   ├── App.jsx
│   │   ├── components/              # Reusable components
│   │   │   ├── Navbar.jsx
│   │   │   ├── Sidebar.jsx
│   │   │   ├── IncidentCard.jsx
│   │   │   ├── AlertPanel.jsx
│   │   │   ├── ThreatChart.jsx
│   │   │   └── ConfirmDialog.jsx
│   │   ├── pages/                   # Page components
│   │   │   ├── Dashboard.jsx
│   │   │   ├── Incidents.jsx
│   │   │   ├── IncidentDetail.jsx
│   │   │   ├── Threats.jsx
│   │   │   ├── Logs.jsx
│   │   │   ├── Settings.jsx
│   │   │   ├── Users.jsx
│   │   │   └── Login.jsx
│   │   ├── hooks/                   # Custom React hooks
│   │   │   ├── useAuth.js
│   │   │   ├── useApi.js
│   │   │   └── useNotification.js
│   │   ├── services/                # API client services
│   │   │   ├── api.js
│   │   │   ├── auth.service.js
│   │   │   ├── incident.service.js
│   │   │   ├── threat.service.js
│   │   │   └── log.service.js
│   │   ├── store/                   # Redux state management
│   │   │   ├── store.js
│   │   │   ├── authSlice.js
│   │   │   ├── incidentSlice.js
│   │   │   └── uiSlice.js
│   │   ├── styles/
│   │   │   ├── index.css
│   │   │   ├── dashboard.css
│   │   │   └── responsive.css
│   │   └── utils/
│   │       ├── constants.js
│   │       ├── formatters.js
│   │       └── validators.js
│   ├── public/
│   │   ├── index.html
│   │   ├── favicon.ico
│   │   └── logo.png
│   ├── package.json
│   ├── .env.example
│   └── .gitignore
│
├── ai-models/                        # ML/AI Models
│   ├── anomaly_detection/           # Isolation Forest, LSTM
│   │   ├── __init__.py
│   │   ├── model.py
│   │   ├── preprocessor.py
│   │   ├── trainer.py
│   │   └── predictor.py
│   ├── vpn_tor_detection/           # Classification
│   │   ├── __init__.py
│   │   ├── model.py
│   │   ├── feature_extractor.py
│   │   └── classifier.py
│   ├── threat_scoring/              # Threat calculation
│   │   ├── __init__.py
│   │   ├── scorer.py
│   │   ├── rules_engine.py
│   │   └── risk_calculator.py
│   ├── behavior_analytics/          # UBA
│   │   ├── __init__.py
│   │   ├── model.py
│   │   └── analyzer.py
│   ├── data/
│   │   ├── training/                # Training datasets
│   │   │   ├── normal_logs.csv
│   │   │   ├── attack_logs.csv
│   │   │   └── vpn_tor_data.csv
│   │   └── models/                  # Trained artifacts
│   │       ├── anomaly_forest.pkl
│   │       ├── vpn_classifier.pkl
│   │       └── threat_scorer.pkl
│   ├── tests/
│   │   ├── test_anomaly.py
│   │   ├── test_vpn_detection.py
│   │   └── test_threat_scoring.py
│   └── requirements.txt
│
├── cloud-integrations/              # Cloud Adapters
│   ├── cloudflare/
│   │   ├── __init__.py
│   │   ├── client.py
│   │   ├── api_handler.py
│   │   └── firewall_rules.py
│   ├── aws/
│   │   ├── __init__.py
│   │   ├── waf_client.py
│   │   ├── waf_handler.py
│   │   └── security_hub.py
│   └── firewall/
│       ├── __init__.py
│       ├── iptables_handler.py
│       ├── pf_handler.py             # macOS
│       └── windows_firewall.py       # Windows
│
├── agents/                           # Background Agents
│   ├── log-ingestion/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── collector.py
│   │   ├── parser.py
│   │   └── normalizer.py
│   ├── monitoring/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── analyzer.py
│   │   └── detector.py
│   ├── alerting/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── dispatcher.py
│   │   ├── email_handler.py
│   │   ├── sms_handler.py
│   │   └── webhook_handler.py
│   └── playbooks/
│       ├── __init__.py
│       ├── main.py
│       ├── executor.py
│       └── templates/
│           ├── isolate_host.yml
│           ├── block_ip.yml
│           └── reset_mfa.yml
│
├── scripts/                          # Automation Scripts
│   ├── setup-windows.bat
│   ├── setup-linux.sh
│   ├── deploy.sh
│   ├── migrate-db.sh
│   ├── backup-db.sh
│   └── init-data.py
│
├── docker/                           # Container Configuration
│   ├── docker-compose.yml
│   ├── Dockerfile.backend
│   ├── Dockerfile.frontend
│   ├── Dockerfile.agent
│   ├── .dockerignore
│   └── nginx.conf                   # Production nginx
│
├── config/                           # Configuration Files
│   ├── logging.yaml
│   ├── monitoring.yaml
│   ├── security.yaml
│   └── alert_rules.yaml
│
├── database/                         # DB Schemas & Migrations
│   ├── schema.sql                   # Main schema
│   ├── init.sql                     # Initialization
│   ├── mongo-init.js                # MongoDB setup
│   └── migrations/
│       ├── v001_initial.sql
│       └── v002_add_fields.sql
│
├── docs/                             # Documentation
│   ├── README.md                    # This file
│   ├── SETUP.md
│   ├── DEPLOYMENT.md
│   ├── SECURITY.md
│   ├── architecture/
│   │   ├── ARCHITECTURE.md
│   │   ├── diagrams.md
│   │   └── data_flow.md
│   ├── api/
│   │   ├── API_SPEC.md
│   │   ├── endpoints.md
│   │   └── examples.md
│   └── deployment/
│       ├── docker.md
│       ├── kubernetes.md
│       └── aws-deployment.md
│
├── .env.example                      # Environment variables template
├── .gitignore                        # Git ignore rules
├── README.md                         # Project README
├── LICENSE                           # License file
└── docker-compose.yml                # Main compose file (root)
```

## Key Notes

1. **Backend**: Pure FastAPI, no monolithic structure
2. **Frontend**: React with Redux for state management
3. **ML Models**: Separate microservice-ready structure
4. **Cloud Integration**: Modular adapters for easy extension
5. **Agents**: Background workers for async tasks
6. **Docker**: Full containerization ready
7. **Scripts**: Setup automation for all platforms
8. **Docs**: Comprehensive documentation

---

**Total Files (Initial)**: ~120+ files
**Total Directories**: ~60+ directories
**LOC (Expected)**: 50,000+ lines

This structure is production-ready and scalable!
