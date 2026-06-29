# 📑 AI-SOC PROJECT INDEX & QUICK REFERENCE

## Quick Navigation

### 📚 Essential Reading (In Order)
1. `README.md` - Project overview (START HERE)
2. `SETUP_COMPLETE.md` - What was created (READ THIS NEXT)
3. `QUICK_START.md` - Installation steps
4. `docs/architecture/ARCHITECTURE.md` - System design
5. `docs/api/API_SPEC.md` - REST API specification
6. `FOLDER_STRUCTURE.md` - Directory organization
7. `PROJECT_STATUS.md` - Development roadmap

---

## 🗂️ Directory Quick Reference

### Root Level Files
```
d:\AI-SOC\
├── .env.example              Environment variables template
├── README.md                 Project overview
├── SETUP_COMPLETE.md         ⭐ What just got created
├── QUICK_START.md            Installation guide
├── FOLDER_STRUCTURE.md       Complete structure visualization
├── PROJECT_STATUS.md         Development roadmap
└── PROJECT_INDEX.md          This file
```

### Backend
```
backend/
├── requirements.txt          Python dependencies (32 packages)
├── app/
│   ├── main.py              FastAPI entry point
│   ├── database/db.py       Database configuration
│   ├── models/models.py     SQLAlchemy ORM models (15 tables)
│   ├── schemas/schemas.py   Pydantic validation schemas (20+)
│   ├── api/routes/          API endpoints (to be built)
│   ├── services/            Business logic (to be built)
│   ├── core/                Configuration & security (to be built)
│   └── utils/               Helper functions (to be built)
└── tests/                   Unit & integration tests (to be built)
```

### Frontend
```
frontend/
├── package.json             Node dependencies
├── vite.config.js           Build configuration
├── src/
│   ├── index.jsx            React entry point
│   ├── App.jsx              Root component
│   ├── services/api.js      API client
│   ├── styles/index.css     Global styles
│   ├── components/          Reusable components (to be built)
│   ├── pages/               Page components (to be built)
│   ├── hooks/               Custom hooks (to be built)
│   ├── store/               Redux state (to be built)
│   └── utils/               Utilities (to be built)
└── public/index.html        HTML template
```

### AI/ML Models
```
ai-models/
├── anomaly_detection/       Isolation Forest, LSTM
├── vpn_tor_detection/       ML classification
├── threat_scoring/          Risk calculation
├── behavior_analytics/      UBA engine
└── data/
    ├── training/            Training datasets
    └── models/              Trained artifacts
```

### Cloud Integration
```
cloud-integrations/
├── cloudflare/              Cloudflare API adapter
├── aws/                     AWS WAF adapter
└── firewall/                iptables & OS firewall
```

### Agents (Background Workers)
```
agents/
├── log-ingestion/           Log collection agent
├── monitoring/              Real-time monitoring agent
├── alerting/                Alert dispatcher agent
└── playbooks/               Automation executor agent
```

### Docker
```
docker/
├── docker-compose.yml       Full stack orchestration
├── Dockerfile.backend       Backend container
├── Dockerfile.frontend      Frontend container
├── Dockerfile.agent         Agent container template
└── nginx.conf               Nginx config (production)
```

### Documentation
```
docs/
├── api/
│   ├── API_SPEC.md         REST API specification
│   ├── endpoints.md         Detailed endpoints
│   └── examples.md          Code examples
├── architecture/
│   ├── ARCHITECTURE.md      System design & diagrams
│   ├── diagrams.md          ASCII diagrams
│   └── data_flow.md         Data flow documentation
└── deployment/
    ├── docker.md            Docker deployment
    ├── kubernetes.md        K8s deployment
    └── aws-deployment.md    AWS deployment guide
```

### Database
```
database/
├── schema.sql               PostgreSQL main schema (15 tables)
├── init.sql                 Initialization script
├── mongo-init.js            MongoDB setup
└── migrations/              Database migrations (to be built)
```

### Scripts
```
scripts/
├── setup-windows.bat        Windows setup automation
├── setup-linux.sh           Linux/WSL2 setup automation
├── deploy.sh                Deployment script (to be built)
├── migrate-db.sh            Database migration (to be built)
├── backup-db.sh             Database backup (to be built)
└── init-data.py             Sample data initialization (to be built)
```

### Configuration
```
config/
├── logging.yaml             Logging configuration
├── monitoring.yaml          Monitoring setup
├── security.yaml            Security policies
└── alert_rules.yaml         Alert rules engine
```

---

## 🔑 Key Files to Remember

### For Backend Development
- `backend/requirements.txt` - Add/remove Python packages here
- `backend/app/main.py` - FastAPI app entry point
- `backend/app/models/models.py` - Define database tables here
- `backend/app/schemas/schemas.py` - Define request/response schemas here

### For Frontend Development
- `frontend/package.json` - Add/remove Node packages here
- `frontend/src/App.jsx` - Root component
- `frontend/src/services/api.js` - Modify API calls here
- `frontend/src/styles/index.css` - Global styles

### For ML/AI Development
- `ai-models/anomaly_detection/model.py` - Build anomaly detector
- `ai-models/vpn_tor_detection/model.py` - VPN/Tor classifier
- `ai-models/threat_scoring/scorer.py` - Threat scoring logic
- `ai-models/data/training/` - Add training data here

### For Cloud Integration
- `cloud-integrations/cloudflare/client.py` - Cloudflare adapter
- `cloud-integrations/aws/waf_client.py` - AWS WAF adapter
- `cloud-integrations/firewall/iptables_handler.py` - iptables adapter

### For Database
- `database/schema.sql` - PostgreSQL schema
- `database/mongo-init.js` - MongoDB initialization
- `.env` - Database credentials and URLs

### For Deployment
- `docker/docker-compose.yml` - Services orchestration
- `Dockerfile.backend`, `Dockerfile.frontend` - Container images
- `scripts/setup-windows.bat` or `scripts/setup-linux.sh` - Setup automation

---

## 📊 File Statistics

| Component | Files | Directories | Status |
|-----------|-------|------------|--------|
| Backend | 8 | 12 | Starter ready |
| Frontend | 6 | 9 | Starter ready |
| AI/ML | 0 | 8 | Structure ready |
| Cloud Integration | 0 | 4 | Structure ready |
| Agents | 0 | 5 | Structure ready |
| Docker | 4 | 1 | Ready |
| Database | 3 | 2 | Schema ready |
| Documentation | 6 | 5 | Complete |
| Scripts | 2 | 1 | Ready |
| **TOTAL** | **~50** | **~60** | **Foundation Complete** |

---

## 🚀 Quick Start Commands

### Setup (One-time)
```bash
# Windows
scripts\setup-windows.bat

# Linux/WSL2
bash scripts/setup-linux.sh
```

### Development (Daily)
```bash
# Start all services
docker-compose -f docker/docker-compose.yml up -d

# Check status
docker-compose -f docker/docker-compose.yml ps

# View logs
docker-compose -f docker/docker-compose.yml logs -f backend

# Stop services
docker-compose -f docker/docker-compose.yml down
```

### Backend Development
```bash
cd backend
python -m venv venv
source venv/bin/activate  # or: venv\Scripts\activate (Windows)
pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

### Frontend Development
```bash
cd frontend
npm install
npm start
```

---

## 📋 Next Steps Checklist

- [ ] Read `SETUP_COMPLETE.md` first
- [ ] Read `QUICK_START.md` for setup
- [ ] Copy `.env.example` to `.env`
- [ ] Fill in credentials in `.env`
- [ ] Run setup script or Docker
- [ ] Verify all services running
- [ ] Choose which component to build (Backend/Frontend/ML/Cloud/Agents)
- [ ] Ask for code generation for chosen component
- [ ] Begin development

---

## 🔗 External Resources

### Official Documentation
- FastAPI: https://fastapi.tiangolo.com
- React: https://react.dev
- PostgreSQL: https://postgresql.org/docs
- MongoDB: https://docs.mongodb.com
- Docker: https://docs.docker.com
- TensorFlow: https://tensorflow.org
- Scikit-learn: https://scikit-learn.org

### Learning Resources
- FastAPI Tutorial: https://fastapi.tiangolo.com/tutorial/
- React Tutorial: https://react.dev/learn
- SQL Tutorial: https://www.w3schools.com/sql/
- Docker Tutorial: https://www.docker.com/101-tutorial/

### Security Resources
- OWASP Top 10: https://owasp.org/www-project-top-ten/
- API Security: https://cheatsheetseries.owasp.org/cheatsheets/REST_API_Security_Cheat_Sheet.html
- JWT Best Practices: https://tools.ietf.org/html/rfc8949

---

## ❓ FAQ

### Q: Where do I add my own code?
**A:** Start with the components in `backend/app/api/routes/` and `frontend/src/components/`

### Q: How do I add a new Python package?
**A:** Add to `backend/requirements.txt`, then run `pip install -r requirements.txt`

### Q: How do I add a new NPM package?
**A:** Run `npm install package-name` in the `frontend/` directory

### Q: How do I run just the backend without Docker?
**A:** See "Backend Development" section above

### Q: Where do I add environment variables?
**A:** Create `.env` file from `.env.example`, then add your values

### Q: How do I reset the database?
**A:** Run `docker-compose down -v` then `docker-compose up -d` (Docker) or delete and recreate PostgreSQL database

### Q: How do I deploy to production?
**A:** See `docs/deployment/` folder for detailed guides

---

## 💡 Pro Tips

1. **Always** create `.env` before running services
2. **Use Docker** for consistent development environment
3. **Read the API spec** before writing API calls
4. **Follow database schema** when adding new data
5. **Commit frequently** to version control
6. **Test locally** before deploying
7. **Use branches** for feature development
8. **Keep secrets** in `.env`, never in code

---

## 🆘 Getting Help

1. Check the relevant documentation file
2. Search in the README files
3. Review the QUICK_START.md
4. Check error messages carefully
5. Verify `.env` configuration
6. Check Docker logs: `docker-compose logs service-name`
7. Check Python logs: look in `backend/logs/`

---

## 📞 Contact & Support

For issues:
1. Check documentation first
2. Review GitHub issues
3. Post in #ai-soc-support channel
4. Contact the development team

---

**Last Updated:** November 19, 2025
**Project Status:** Foundation Complete ✅
**Ready to Build:** Yes! Choose your component and let's go! 🚀
