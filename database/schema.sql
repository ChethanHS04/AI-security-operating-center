-- ============================================
-- AI-SOC Database Schema - PostgreSQL
-- ============================================

-- Enable Extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";
CREATE EXTENSION IF NOT EXISTS "postgis";

-- ============================================
-- USERS & AUTHENTICATION
-- ============================================

CREATE TABLE users (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    email VARCHAR(255) UNIQUE NOT NULL,
    username VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    full_name VARCHAR(255),
    is_active BOOLEAN DEFAULT true,
    is_superuser BOOLEAN DEFAULT false,
    is_verified BOOLEAN DEFAULT false,
    mfa_enabled BOOLEAN DEFAULT false,
    mfa_secret VARCHAR(255),
    last_login TIMESTAMP,
    last_ip_address INET,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX users_email (email),
    INDEX users_username (username)
);

CREATE TABLE audit_logs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id) ON DELETE SET NULL,
    action VARCHAR(100) NOT NULL,
    resource_type VARCHAR(100),
    resource_id VARCHAR(255),
    changes JSONB,
    ip_address INET,
    user_agent TEXT,
    status VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX audit_user_id (user_id),
    INDEX audit_action (action),
    INDEX audit_created_at (created_at)
);

-- ============================================
-- LOGS & EVENTS
-- ============================================

CREATE TABLE raw_logs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    log_type VARCHAR(50) NOT NULL,
    source_ip INET,
    destination_ip INET,
    source_port INTEGER,
    destination_port INTEGER,
    protocol VARCHAR(20),
    action VARCHAR(50),
    message TEXT,
    severity VARCHAR(20),
    raw_data JSONB NOT NULL,
    ingestion_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    event_timestamp TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX logs_source_ip (source_ip),
    INDEX logs_severity (severity),
    INDEX logs_created_at (created_at)
);

CREATE TABLE normalized_logs (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    raw_log_id UUID REFERENCES raw_logs(id) ON DELETE CASCADE,
    normalized_data JSONB NOT NULL,
    enriched_data JSONB,
    is_duplicate BOOLEAN DEFAULT false,
    duplicate_of UUID REFERENCES normalized_logs(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX logs_raw_id (raw_log_id)
);

-- ============================================
-- THREATS & INCIDENTS
-- ============================================

CREATE TABLE incidents (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    incident_number BIGSERIAL UNIQUE,
    title VARCHAR(500) NOT NULL,
    description TEXT,
    severity VARCHAR(20) NOT NULL DEFAULT 'medium',
    status VARCHAR(50) NOT NULL DEFAULT 'open',
    threat_type VARCHAR(100),
    threat_score DECIMAL(3, 2) DEFAULT 0.0,
    source_ip INET,
    target_ip INET,
    affected_user_id VARCHAR(255),
    affected_asset_id VARCHAR(255),
    attack_vector VARCHAR(100),
    mitigations TEXT,
    assigned_to UUID REFERENCES users(id) ON DELETE SET NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    resolved_at TIMESTAMP,
    INDEX incidents_severity (severity),
    INDEX incidents_status (status),
    INDEX incidents_created_at (created_at),
    INDEX incidents_source_ip (source_ip)
);

CREATE TABLE incident_evidence (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    incident_id UUID NOT NULL REFERENCES incidents(id) ON DELETE CASCADE,
    evidence_type VARCHAR(100),
    evidence_data JSONB NOT NULL,
    log_id UUID REFERENCES raw_logs(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE alerts (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    incident_id UUID REFERENCES incidents(id) ON DELETE CASCADE,
    alert_type VARCHAR(100) NOT NULL,
    alert_level VARCHAR(20) NOT NULL,
    message TEXT NOT NULL,
    recipients TEXT[],
    delivery_status VARCHAR(50),
    sent_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX alerts_incident_id (incident_id),
    INDEX alerts_created_at (created_at)
);

-- ============================================
-- THREAT INTELLIGENCE
-- ============================================

CREATE TABLE threat_indicators (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    indicator_type VARCHAR(50) NOT NULL,
    indicator_value VARCHAR(500) NOT NULL,
    threat_level VARCHAR(20) NOT NULL,
    source VARCHAR(100),
    confidence DECIMAL(3, 2),
    ttl INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expires_at TIMESTAMP,
    UNIQUE(indicator_type, indicator_value),
    INDEX indicators_value (indicator_value),
    INDEX indicators_expires (expires_at)
);

CREATE TABLE blocked_ips (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    ip_address INET NOT NULL UNIQUE,
    reason VARCHAR(255),
    block_level VARCHAR(50),
    blocked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    expires_at TIMESTAMP,
    cloudflare_rule_id VARCHAR(255),
    aws_waf_rule_id VARCHAR(255),
    iptables_rule_id VARCHAR(255),
    status VARCHAR(50) DEFAULT 'active',
    INDEX blocked_ips_status (status),
    INDEX blocked_ips_expires (expires_at)
);

-- ============================================
-- USER BEHAVIOR ANALYTICS
-- ============================================

CREATE TABLE user_profiles (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_id UUID REFERENCES users(id) ON DELETE CASCADE,
    device_id VARCHAR(255),
    device_fingerprint VARCHAR(500),
    last_location JSONB,
    last_login_time TIMESTAMP,
    avg_login_hour DECIMAL(5, 2),
    avg_login_day VARCHAR(20),
    trusted_networks TEXT[],
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE user_behaviors (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    user_profile_id UUID REFERENCES user_profiles(id) ON DELETE CASCADE,
    behavior_type VARCHAR(100),
    anomaly_score DECIMAL(3, 2),
    is_anomalous BOOLEAN DEFAULT false,
    context JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX behaviors_user_profile (user_profile_id),
    INDEX behaviors_anomaly (is_anomalous)
);

-- ============================================
-- ML MODELS & PREDICTIONS
-- ============================================

CREATE TABLE ml_models (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    model_name VARCHAR(255) NOT NULL,
    model_type VARCHAR(100) NOT NULL,
    version VARCHAR(50),
    trained_at TIMESTAMP,
    accuracy DECIMAL(5, 4),
    precision DECIMAL(5, 4),
    recall DECIMAL(5, 4),
    f1_score DECIMAL(5, 4),
    model_path VARCHAR(500),
    is_active BOOLEAN DEFAULT false,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE predictions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    model_id UUID REFERENCES ml_models(id) ON DELETE SET NULL,
    input_data JSONB NOT NULL,
    prediction VARCHAR(100),
    confidence DECIMAL(3, 2),
    is_correct BOOLEAN,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX predictions_created_at (created_at)
);

-- ============================================
-- FIREWALL & BLOCKING
-- ============================================

CREATE TABLE firewall_rules (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    rule_name VARCHAR(255) NOT NULL,
    rule_type VARCHAR(50),
    action VARCHAR(50) NOT NULL,
    source_ip INET,
    destination_ip INET,
    port INTEGER,
    protocol VARCHAR(20),
    enabled BOOLEAN DEFAULT true,
    cloudflare_id VARCHAR(255),
    aws_waf_id VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE block_actions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    incident_id UUID REFERENCES incidents(id),
    blocked_entity VARCHAR(255),
    block_type VARCHAR(50),
    reason TEXT,
    duration_minutes INTEGER,
    cloudflare_status VARCHAR(50),
    aws_status VARCHAR(50),
    iptables_status VARCHAR(50),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    executed_at TIMESTAMP,
    INDEX block_incident (incident_id)
);

-- ============================================
-- PLAYBOOKS & AUTOMATION
-- ============================================

CREATE TABLE playbooks (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL,
    description TEXT,
    trigger_condition JSONB,
    actions JSONB NOT NULL,
    enabled BOOLEAN DEFAULT true,
    created_by UUID REFERENCES users(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE playbook_executions (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    playbook_id UUID REFERENCES playbooks(id) ON DELETE CASCADE,
    incident_id UUID REFERENCES incidents(id),
    status VARCHAR(50),
    execution_log JSONB,
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============================================
-- METRICS & MONITORING
-- ============================================

CREATE TABLE metrics (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    metric_name VARCHAR(100) NOT NULL,
    metric_value DECIMAL(12, 4),
    metric_unit VARCHAR(50),
    tags JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    INDEX metrics_name (metric_name),
    INDEX metrics_created_at (created_at)
);

-- ============================================
-- CONFIGURATION
-- ============================================

CREATE TABLE configurations (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    config_key VARCHAR(255) UNIQUE NOT NULL,
    config_value TEXT NOT NULL,
    config_type VARCHAR(50),
    description TEXT,
    is_sensitive BOOLEAN DEFAULT false,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ============================================
-- CREATE INDEXES FOR PERFORMANCE
-- ============================================

CREATE INDEX idx_incidents_timestamp ON incidents(created_at DESC);
CREATE INDEX idx_logs_timestamp ON raw_logs(created_at DESC);
CREATE INDEX idx_alerts_timestamp ON alerts(created_at DESC);

-- ============================================
-- CREATE VIEWS FOR COMMON QUERIES
-- ============================================

CREATE VIEW active_threats AS
SELECT 
    i.id,
    i.incident_number,
    i.title,
    i.severity,
    i.threat_score,
    i.created_at,
    COUNT(e.id) as evidence_count
FROM incidents i
LEFT JOIN incident_evidence e ON i.id = e.incident_id
WHERE i.status IN ('open', 'in_progress')
GROUP BY i.id;

CREATE VIEW threat_timeline AS
SELECT 
    created_at,
    COUNT(*) as incident_count,
    AVG(threat_score) as avg_threat_score,
    MAX(threat_score) as max_threat_score
FROM incidents
GROUP BY DATE(created_at);
