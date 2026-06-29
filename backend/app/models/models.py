"""
SQLAlchemy ORM Models
"""

from datetime import datetime
from sqlalchemy import Column, String, Integer, Float, Boolean, DateTime, Text, ForeignKey, JSON, INET
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import UUID
import uuid

from app.database.db import Base

class User(Base):
    """User Model"""
    __tablename__ = "users"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, nullable=False, index=True)
    username = Column(String(100), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    full_name = Column(String(255))
    is_active = Column(Boolean, default=True)
    is_superuser = Column(Boolean, default=False)
    is_verified = Column(Boolean, default=False)
    mfa_enabled = Column(Boolean, default=False)
    mfa_secret = Column(String(255))
    last_login = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    # Relationships
    incidents = relationship("Incident", back_populates="assigned_user")
    audit_logs = relationship("AuditLog", back_populates="user")

class AuditLog(Base):
    """Audit Log Model"""
    __tablename__ = "audit_logs"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    action = Column(String(100), nullable=False, index=True)
    resource_type = Column(String(100))
    resource_id = Column(String(255))
    changes = Column(JSON)
    ip_address = Column(INET)
    user_agent = Column(Text)
    status = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    # Relationships
    user = relationship("User", back_populates="audit_logs")

class RawLog(Base):
    """Raw Log Model"""
    __tablename__ = "raw_logs"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    log_type = Column(String(50), nullable=False)
    source_ip = Column(INET, index=True)
    destination_ip = Column(INET)
    source_port = Column(Integer)
    destination_port = Column(Integer)
    protocol = Column(String(20))
    action = Column(String(50))
    message = Column(Text)
    severity = Column(String(20), index=True)
    raw_data = Column(JSON, nullable=False)
    ingestion_timestamp = Column(DateTime, default=datetime.utcnow)
    event_timestamp = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    # Relationships
    normalized_logs = relationship("NormalizedLog", back_populates="raw_log")
    evidence = relationship("IncidentEvidence", back_populates="log")

class NormalizedLog(Base):
    """Normalized Log Model"""
    __tablename__ = "normalized_logs"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    raw_log_id = Column(UUID(as_uuid=True), ForeignKey("raw_logs.id"))
    normalized_data = Column(JSON, nullable=False)
    enriched_data = Column(JSON)
    is_duplicate = Column(Boolean, default=False)
    duplicate_of = Column(UUID(as_uuid=True), ForeignKey("normalized_logs.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    raw_log = relationship("RawLog", back_populates="normalized_logs")

class Incident(Base):
    """Incident Model"""
    __tablename__ = "incidents"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    incident_number = Column(Integer, unique=True, nullable=False)
    title = Column(String(500), nullable=False)
    description = Column(Text)
    severity = Column(String(20), default="medium", index=True)
    status = Column(String(50), default="open", index=True)
    threat_type = Column(String(100))
    threat_score = Column(Float, default=0.0)
    source_ip = Column(INET, index=True)
    target_ip = Column(INET)
    affected_user_id = Column(String(255))
    affected_asset_id = Column(String(255))
    attack_vector = Column(String(100))
    mitigations = Column(Text)
    assigned_to = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    resolved_at = Column(DateTime)
    
    # Relationships
    assigned_user = relationship("User", back_populates="incidents")
    evidence = relationship("IncidentEvidence", back_populates="incident", cascade="all, delete-orphan")
    alerts = relationship("Alert", back_populates="incident", cascade="all, delete-orphan")
    block_actions = relationship("BlockAction", back_populates="incident")

class IncidentEvidence(Base):
    """Incident Evidence Model"""
    __tablename__ = "incident_evidence"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    incident_id = Column(UUID(as_uuid=True), ForeignKey("incidents.id"))
    evidence_type = Column(String(100))
    evidence_data = Column(JSON, nullable=False)
    log_id = Column(UUID(as_uuid=True), ForeignKey("raw_logs.id"), nullable=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    # Relationships
    incident = relationship("Incident", back_populates="evidence")
    log = relationship("RawLog", back_populates="evidence")

class Alert(Base):
    """Alert Model"""
    __tablename__ = "alerts"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    incident_id = Column(UUID(as_uuid=True), ForeignKey("incidents.id"))
    alert_type = Column(String(100), nullable=False)
    alert_level = Column(String(20), nullable=False)
    message = Column(Text, nullable=False)
    recipients = Column(JSON)
    delivery_status = Column(String(50))
    sent_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow, index=True)
    
    # Relationships
    incident = relationship("Incident", back_populates="alerts")

class ThreatIndicator(Base):
    """Threat Indicator Model"""
    __tablename__ = "threat_indicators"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    indicator_type = Column(String(50), nullable=False)
    indicator_value = Column(String(500), nullable=False)
    threat_level = Column(String(20), nullable=False)
    source = Column(String(100))
    confidence = Column(Float)
    ttl = Column(Integer)
    created_at = Column(DateTime, default=datetime.utcnow)
    expires_at = Column(DateTime, index=True)

class BlockedIP(Base):
    """Blocked IP Model"""
    __tablename__ = "blocked_ips"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    ip_address = Column(INET, unique=True, nullable=False)
    reason = Column(String(255))
    block_level = Column(String(50))
    blocked_at = Column(DateTime, default=datetime.utcnow)
    expires_at = Column(DateTime, index=True)
    cloudflare_rule_id = Column(String(255))
    aws_waf_rule_id = Column(String(255))
    iptables_rule_id = Column(String(255))
    status = Column(String(50), default="active", index=True)

class BlockAction(Base):
    """Block Action Model"""
    __tablename__ = "block_actions"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    incident_id = Column(UUID(as_uuid=True), ForeignKey("incidents.id"))
    blocked_entity = Column(String(255))
    block_type = Column(String(50))
    reason = Column(Text)
    duration_minutes = Column(Integer)
    cloudflare_status = Column(String(50))
    aws_status = Column(String(50))
    iptables_status = Column(String(50))
    created_at = Column(DateTime, default=datetime.utcnow)
    executed_at = Column(DateTime)
    
    # Relationships
    incident = relationship("Incident", back_populates="block_actions")

class Playbook(Base):
    """Playbook Model"""
    __tablename__ = "playbooks"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    name = Column(String(255), nullable=False)
    description = Column(Text)
    trigger_condition = Column(JSON)
    actions = Column(JSON, nullable=False)
    enabled = Column(Boolean, default=True)
    created_by = Column(UUID(as_uuid=True), ForeignKey("users.id"))
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

class PlaybookExecution(Base):
    """Playbook Execution Model"""
    __tablename__ = "playbook_executions"
    
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    playbook_id = Column(UUID(as_uuid=True), ForeignKey("playbooks.id"))
    incident_id = Column(UUID(as_uuid=True), ForeignKey("incidents.id"))
    status = Column(String(50))
    execution_log = Column(JSON)
    started_at = Column(DateTime)
    completed_at = Column(DateTime)
    created_at = Column(DateTime, default=datetime.utcnow)
