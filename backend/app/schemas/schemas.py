"""
Pydantic schemas for request/response validation
"""

from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional, List
from enum import Enum

# ============================================
# Enums
# ============================================

class SeverityLevel(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"

class IncidentStatus(str, Enum):
    OPEN = "open"
    IN_PROGRESS = "in_progress"
    RESOLVED = "resolved"
    CLOSED = "closed"

class ThreatType(str, Enum):
    MALWARE = "malware"
    PHISHING = "phishing"
    DDOS = "ddos"
    BRU TE_FORCE = "brute_force"
    SQL_INJECTION = "sql_injection"
    XSS = "xss"
    SUSPICIOUS_LOGIN = "suspicious_login"
    UNKNOWN = "unknown"

# ============================================
# User Schemas
# ============================================

class UserBase(BaseModel):
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=100)
    full_name: Optional[str] = None

class UserCreate(UserBase):
    password: str = Field(..., min_length=8)

class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    is_active: Optional[bool] = None

class UserResponse(UserBase):
    id: str
    is_active: bool
    is_superuser: bool
    is_verified: bool
    created_at: datetime

    class Config:
        from_attributes = True

# ============================================
# Log Schemas
# ============================================

class LogBase(BaseModel):
    log_type: str
    severity: SeverityLevel
    message: str
    source_ip: Optional[str] = None
    destination_ip: Optional[str] = None
    protocol: Optional[str] = None
    action: Optional[str] = None

class LogCreate(LogBase):
    raw_data: dict

class LogResponse(LogBase):
    id: str
    created_at: datetime

    class Config:
        from_attributes = True

# ============================================
# Incident Schemas
# ============================================

class IncidentBase(BaseModel):
    title: str = Field(..., min_length=10, max_length=500)
    description: Optional[str] = None
    severity: SeverityLevel = SeverityLevel.MEDIUM
    threat_type: Optional[ThreatType] = None
    source_ip: Optional[str] = None
    target_ip: Optional[str] = None

class IncidentCreate(IncidentBase):
    pass

class IncidentUpdate(BaseModel):
    status: Optional[IncidentStatus] = None
    severity: Optional[SeverityLevel] = None
    description: Optional[str] = None
    assigned_to: Optional[str] = None

class IncidentResponse(IncidentBase):
    id: str
    incident_number: int
    status: IncidentStatus
    threat_score: float
    created_at: datetime
    updated_at: datetime
    resolved_at: Optional[datetime] = None

    class Config:
        from_attributes = True

# ============================================
# Alert Schemas
# ============================================

class AlertCreate(BaseModel):
    incident_id: str
    alert_type: str
    alert_level: SeverityLevel
    message: str
    recipients: List[str]

class AlertResponse(AlertCreate):
    id: str
    sent_at: Optional[datetime] = None
    created_at: datetime

    class Config:
        from_attributes = True

# ============================================
# Blocking Schemas
# ============================================

class BlockIPRequest(BaseModel):
    ip_address: str
    reason: str
    duration_minutes: int = 60
    block_level: str = "global"

class BlockIPResponse(BaseModel):
    id: str
    ip_address: str
    status: str
    cloudflare: Optional[str] = None
    aws_waf: Optional[str] = None
    iptables: Optional[str] = None

    class Config:
        from_attributes = True

# ============================================
# Authentication Schemas
# ============================================

class TokenResponse(BaseModel):
    access_token: str
    refresh_token: Optional[str] = None
    expires_in: int
    token_type: str = "bearer"

class LoginRequest(BaseModel):
    email: EmailStr
    password: str

# ============================================
# Dashboard Schemas
# ============================================

class DashboardSummary(BaseModel):
    active_incidents: int
    total_alerts_today: int
    blocked_ips_count: int
    threat_level: str
    uptime_percentage: float
    critical_threats: int
