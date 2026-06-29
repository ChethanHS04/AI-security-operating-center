"""
AI-SOC Backend - Main Application Entry Point
FastAPI application for Security Operations Center
"""

import os
import logging
from contextlib import asynccontextmanager
from datetime import datetime
from typing import Optional
import json

from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, String, Integer, DateTime, Boolean
from sqlalchemy.orm import sessionmaker, Session, declarative_base
from sqlalchemy.pool import StaticPool
import uuid

# ============================================
# LOGGING CONFIGURATION
# ============================================
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# ============================================
# CONFIGURATION
# ============================================
DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///./ai_soc.db')

# ============================================
# DATABASE MODELS
# ============================================
Base = declarative_base()

class User(Base):
    """User model for authentication"""
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    full_name = Column(String, default="")
    role = Column(String, default="user")
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

class Incident(Base):
    """Incident model"""
    __tablename__ = "incidents"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = Column(String, index=True)
    description = Column(String)
    severity = Column(String)
    status = Column(String, default="open")
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow)

class Alert(Base):
    """Alert model"""
    __tablename__ = "alerts"

    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = Column(String, index=True)
    description = Column(String)
    alert_type = Column(String)
    severity = Column(String)
    source = Column(String, default="system")
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    is_read = Column(Boolean, default=False)

# ============================================
# DATABASE CONNECTION
# ============================================
if 'sqlite' in DATABASE_URL:
    engine = create_engine(
        DATABASE_URL,
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
else:
    engine = create_engine(DATABASE_URL, pool_pre_ping=True)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base.metadata.create_all(bind=engine)

def get_db():
    """Get database session"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ============================================
# SCHEMAS (Pydantic Models)
# ============================================

class LoginRequest(BaseModel):
    username: str
    password: str

class IncidentBase(BaseModel):
    title: str
    description: str
    severity: str
    status: str = "open"

class AlertBase(BaseModel):
    title: str
    description: str
    alert_type: str
    severity: str
    source: str = "system"

# ============================================
# STARTUP/SHUTDOWN
# ============================================

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager"""
    logger.info("🚀 AI-SOC Backend Starting...")
    
    # Create demo data
    db = SessionLocal()
    try:
        user_count = db.query(User).count()
        if user_count == 0:
            logger.info("📝 Creating demo data...")
            demo_user = User(
                username="admin",
                email="admin@example.com",
                full_name="Admin User",
                role="admin",
                is_active=True
            )
            db.add(demo_user)
            db.commit()
            logger.info("✅ Demo user created (admin/admin)")
    finally:
        db.close()
    
    yield
    logger.info("🛑 AI-SOC Backend Shutting Down...")

# ============================================
# FASTAPI APPLICATION
# ============================================

app = FastAPI(
    title="AI-SOC Backend",
    description="Cloud-Based Security Operations Center API",
    version="1.0.0",
    lifespan=lifespan,
    openapi_url=None  # Disable OpenAPI for now to avoid Pydantic schema gen issues
)

# ============================================
# MIDDLEWARE
# ============================================

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173", "*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["localhost", "127.0.0.1", "*.example.com"]
)

# ============================================
# AUTHENTICATION ROUTES
# ============================================

@app.post("/api/v1/auth/login")
async def login(credentials: LoginRequest, db: Session = Depends(get_db)):
    """Login user with username and password"""
    user = db.query(User).filter(User.username == credentials.username).first()
    
    if not user:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    if not user.is_active:
        raise HTTPException(status_code=403, detail="User is inactive")
    
    logger.info(f"🔐 User logged in: {user.username}")
    
    return {
        "access_token": f"demo_token_{user.id}",
        "token_type": "bearer",
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "role": user.role,
            "full_name": user.full_name,
            "is_active": user.is_active,
            "created_at": user.created_at.isoformat()
        }
    }

# ============================================
# HEALTH CHECK ROUTES
# ============================================

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "AI-SOC Backend",
        "timestamp": datetime.utcnow().isoformat()
    }

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "🛡️ AI-SOC Backend API",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health"
    }

# ============================================
# INCIDENT ROUTES
# ============================================

@app.get("/api/v1/incidents")
async def list_incidents(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    """List all incidents"""
    incidents = db.query(Incident).offset(skip).limit(limit).all()
    return [
        {
            "id": i.id,
            "title": i.title,
            "description": i.description,
            "severity": i.severity,
            "status": i.status,
            "created_at": i.created_at.isoformat() if i.created_at else None,
            "updated_at": i.updated_at.isoformat() if i.updated_at else None
        }
        for i in incidents
    ]

@app.post("/api/v1/incidents")
async def create_incident(incident: IncidentBase, db: Session = Depends(get_db)):
    """Create new incident"""
    db_incident = Incident(**incident.dict())
    db.add(db_incident)
    db.commit()
    db.refresh(db_incident)
    logger.info(f"🚨 New incident created: {db_incident.id}")
    return {
        "id": db_incident.id,
        "title": db_incident.title,
        "description": db_incident.description,
        "severity": db_incident.severity,
        "status": db_incident.status,
        "created_at": db_incident.created_at.isoformat() if db_incident.created_at else None,
        "updated_at": db_incident.updated_at.isoformat() if db_incident.updated_at else None
    }

@app.get("/api/v1/incidents/{incident_id}")
async def get_incident(incident_id: str, db: Session = Depends(get_db)):
    """Get specific incident"""
    incident = db.query(Incident).filter(Incident.id == incident_id).first()
    if not incident:
        raise HTTPException(status_code=404, detail="Incident not found")
    return {
        "id": incident.id,
        "title": incident.title,
        "description": incident.description,
        "severity": incident.severity,
        "status": incident.status,
        "created_at": incident.created_at.isoformat() if incident.created_at else None,
        "updated_at": incident.updated_at.isoformat() if incident.updated_at else None
    }

# ============================================
# ALERT ROUTES
# ============================================

@app.get("/api/v1/alerts")
async def list_alerts(skip: int = 0, limit: int = 20, db: Session = Depends(get_db)):
    """List all alerts"""
    alerts = db.query(Alert).order_by(Alert.created_at.desc()).offset(skip).limit(limit).all()
    return [
        {
            "id": a.id,
            "title": a.title,
            "description": a.description,
            "alert_type": a.alert_type,
            "severity": a.severity,
            "source": a.source,
            "created_at": a.created_at.isoformat() if a.created_at else None,
            "is_read": a.is_read
        }
        for a in alerts
    ]

@app.post("/api/v1/alerts")
async def create_alert(alert: AlertBase, db: Session = Depends(get_db)):
    """Create new alert"""
    db_alert = Alert(**alert.dict())
    db.add(db_alert)
    db.commit()
    db.refresh(db_alert)
    logger.info(f"🔔 New alert created: {db_alert.id}")
    return {
        "id": db_alert.id,
        "title": db_alert.title,
        "description": db_alert.description,
        "alert_type": db_alert.alert_type,
        "severity": db_alert.severity,
        "source": db_alert.source,
        "created_at": db_alert.created_at.isoformat() if db_alert.created_at else None,
        "is_read": db_alert.is_read
    }

@app.get("/api/v1/alerts/{alert_id}")
async def get_alert(alert_id: str, db: Session = Depends(get_db)):
    """Get specific alert"""
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    return {
        "id": alert.id,
        "title": alert.title,
        "description": alert.description,
        "alert_type": alert.alert_type,
        "severity": alert.severity,
        "source": alert.source,
        "created_at": alert.created_at.isoformat() if alert.created_at else None,
        "is_read": alert.is_read
    }

# ============================================
# STATISTICS ROUTES
# ============================================

@app.get("/api/v1/stats/overview")
async def get_statistics(db: Session = Depends(get_db)):
    """Get system statistics"""
    total_incidents = db.query(Incident).count()
    open_incidents = db.query(Incident).filter(Incident.status == "open").count()
    critical_incidents = db.query(Incident).filter(
        (Incident.severity == "critical") & (Incident.status == "open")
    ).count()
    
    total_alerts = db.query(Alert).count()
    unread_alerts = db.query(Alert).filter(Alert.is_read == False).count()
    
    return {
        "total_incidents": total_incidents,
        "open_incidents": open_incidents,
        "critical_incidents": critical_incidents,
        "total_alerts": total_alerts,
        "unread_alerts": unread_alerts,
        "timestamp": datetime.utcnow().isoformat()
    }

# ============================================
# ERROR HANDLERS
# ============================================

@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    """Custom HTTP exception handler"""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "detail": exc.detail,
            "status_code": exc.status_code,
            "timestamp": datetime.utcnow().isoformat()
        }
    )

# ============================================
# ML/AI ROUTES INTEGRATION
# ============================================

import sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../..')))

try:
    from ai_models.backend_integration import register_ml_routes
    register_ml_routes(app)
    logger.info("✅ ML/AI routes registered successfully")
except ImportError as e:
    logger.warning(f"⚠️  ML/AI routes not available: {str(e)}")
except Exception as e:
    logger.warning(f"⚠️  Failed to register ML routes: {str(e)}")

if __name__ == "__main__":
    logger.info("🚀 Starting AI-SOC Backend on http://localhost:8000")
    logger.info("📚 API Documentation: http://localhost:8000/docs")
    import uvicorn
    uvicorn.run("app.main:app", host="0.0.0.0", port=8000, reload=False)
