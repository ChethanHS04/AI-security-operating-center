# ============================================
# AI-SOC System Architecture
# ============================================

## High-Level Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                        THREAT SOURCES                               │
│  Application Logs │ Firewall Logs │ Web Server Logs │ IDS/IPS Logs │
└────────┬──────────────┬───────────────┬────────────────┬────────────┘
         │              │               │                │
         └──────────────┴───────────────┴────────────────┘
                        │
         ┌──────────────▼──────────────┐
         │   LOG INGESTION AGENT       │
         │  (API + File Watchers)      │
         └──────────────┬──────────────┘
                        │
         ┌──────────────▼──────────────┐
         │   MESSAGE QUEUE (Redis)     │
         │   (Event Normalization)     │
         └──────────────┬──────────────┘
                        │
         ┌──────────────▼──────────────┐
         │    FASTAPI BACKEND          │
         │  ┌────────────────────────┐ │
         │  │ Log Processing Engine  │ │
         │  └────────────┬───────────┘ │
         │               │             │
         │  ┌────────────▼───────────┐ │
         │  │  ML Pipeline          │ │
         │  │ • Anomaly Detection   │ │
         │  │ • VPN/Tor Detection   │ │
         │  │ • Threat Scoring      │ │
         │  │ • UBA Analysis        │ │
         │  └────────────┬───────────┘ │
         │               │             │
         │  ┌────────────▼───────────┐ │
         │  │  Incident Engine      │ │
         │  │ • Risk Calculation    │ │
         │  │ • Alert Generation    │ │
         │  └────────────┬───────────┘ │
         │               │             │
         │  ┌────────────▼───────────┐ │
         │  │  Auto-Response Engine │ │
         │  │ • Block Decision      │ │
         │  │ • Playbook Execution  │ │
         │  └────────────┬───────────┘ │
         └────────┬──────────────────────┘
                  │
        ┌─────────┼─────────┬──────────────────┐
        │         │         │                  │
   ┌────▼──┐  ┌───▼──┐  ┌──▼────┐       ┌─────▼─────┐
   │PostgreSQL│ │MongoDB│ │Redis  │       │ Elasticsearch
   │(Incidents)│(Metrics)│(Cache) │       │(Logs)
   └───────────┘ └──────┘ └────────┘       └───────────┘
        │
   ┌────▼────────────────────────────┐
   │   ALERT DISPATCHER AGENT         │
   │ • Email                          │
   │ • SMS (Twilio)                   │
   │ • Webhooks                       │
   │ • Slack/Teams                    │
   └────┬──────────────────┬──────────┘
        │                  │
   ┌────▼────┐      ┌──────▼─────┐
   │ BLOCK    │      │ SOAR/      │
   │ ENGINE   │      │ PLAYBOOKS  │
   │ • CF API │      │            │
   │ • AWS WAF│      │ • Isolate  │
   │ • iptables       │ • Contain  │
   └──────────┘      │ • Remediate
                     └────────────┘
        │                  │
        └────────┬─────────┘
                 │
        ┌────────▼────────┐
        │  REACT DASHBOARD│
        │  • Real-time    │
        │  • Metrics      │
        │  • Incidents    │
        │  • Alerts       │
        │  • Admin Panel  │
        └─────────────────┘

```

## Component Details

### 1. Log Ingestion Layer
- **API Endpoint**: RESTful interface for log submission
- **Agent Collectors**: File tail, syslog, Fluentd integration
- **Log Normalization**: CEF/LEEF/JSON parsing
- **Deduplication**: Hash-based duplicate detection

### 2. Processing Pipeline
- **Stream Processing**: Real-time log enrichment
- **GeoIP Lookup**: IP geolocation
- **Threat Intel**: IOC matching (VirusTotal, AlienVault)
- **Context Enrichment**: Asset metadata, user info

### 3. AI/ML Engine
- **Anomaly Detection**: Isolation Forest, LSTM networks
- **VPN/Tor Detection**: ML classification
- **Threat Scoring**: Multi-factor risk calculation
- **UBA**: User behavior profiling

### 4. Incident Management
- **Alert Generation**: Rule-based + ML-based
- **Deduplication**: Intelligent grouping
- **Escalation**: Dynamic severity assignment
- **Auto-Response**: Template-based actions

### 5. Block Engine
- **Cloudflare Integration**: Firewall rules
- **AWS WAF**: Rate limiting, IP blocking
- **iptables**: Host-level firewall
- **Immediate Protection**: <1 second blocking

### 6. Dashboard & Analytics
- **Real-time Dashboard**: Live threat visualization
- **Historical Analytics**: Trend analysis
- **Report Generation**: PDF/Email reports
- **Investigation Tools**: Deep packet analysis

---

## Data Flow

### 1. Log Ingestion Flow
```
Raw Log → Normalization → Deduplication → Enrichment → Queue
```

### 2. Analysis Flow
```
Queue → ML Models → Risk Scoring → Incident Creation → Alert
```

### 3. Response Flow
```
Alert → Evaluation → Decision → Action (Block/Isolate) → Playbook
```

---

## Security Architecture

### Authentication
- JWT tokens with 24-hour expiration
- Refresh token rotation
- API key management

### Authorization
- Role-Based Access Control (RBAC)
- Resource-level permissions
- Audit logging

### Encryption
- TLS 1.3 for transport
- AES-256 for data at rest
- End-to-end encryption for sensitive data

### Compliance
- GDPR compliance (data retention)
- HIPAA compliance (audit logs)
- SOC 2 Type II controls

---

## Deployment Architectures

### 1. Single Server (Development)
- All components on one machine
- SQLite/PostgreSQL local
- Suitable for testing

### 2. Multi-Server (Production)
- Load balancer (Nginx/HAProxy)
- Multiple backend instances
- Database replication
- Message queue clustering

### 3. Cloud Native (AWS/GCP/Azure)
- Kubernetes deployment
- Auto-scaling groups
- Managed databases
- CDN for frontend

---

## Performance Characteristics

| Component | Throughput | Latency | Storage |
|-----------|-----------|---------|---------|
| Log Ingestion | 10K logs/sec | <100ms | 1TB/day |
| Anomaly Detection | 1K anomalies/sec | <500ms | N/A |
| Alert Generation | 500 alerts/sec | <1s | 100GB/month |
| Block Response | Immediate | <1s | N/A |

---

## Scalability Considerations

1. **Horizontal Scaling**: Multiple backend instances
2. **Load Balancing**: Round-robin, least-connection
3. **Database Sharding**: By date/tenant
4. **Cache Strategy**: Redis cluster
5. **Queue Management**: Redis streams

---

## Monitoring & Observability

1. **Application Metrics**: Prometheus
2. **Log Aggregation**: ELK Stack
3. **Distributed Tracing**: Jaeger
4. **Health Checks**: Automated endpoints
5. **Alerting**: Grafana

---

## Disaster Recovery

1. **Backup Strategy**: Daily encrypted backups
2. **Recovery Point Objective (RPO)**: 1 hour
3. **Recovery Time Objective (RTO)**: 4 hours
4. **Database Replication**: Asynchronous
5. **Failover**: Automated with health checks
