# ============================================
# API Specification - AI-SOC
# ============================================

## Base URL
```
http://localhost:8000/api/v1
```

## Authentication
All endpoints require JWT Bearer token in header:
```
Authorization: Bearer <jwt_token>
```

---

## 1. AUTHENTICATION ENDPOINTS

### 1.1 Login
```
POST /auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "secure_password"
}

Response 200:
{
  "access_token": "eyJ0eXAi...",
  "refresh_token": "eyJ0eXAi...",
  "expires_in": 86400,
  "user": {
    "id": "uuid",
    "email": "user@example.com",
    "username": "username",
    "role": "analyst"
  }
}
```

### 1.2 Refresh Token
```
POST /auth/refresh
{
  "refresh_token": "eyJ0eXAi..."
}

Response 200:
{
  "access_token": "eyJ0eXAi...",
  "expires_in": 86400
}
```

### 1.3 MFA Setup
```
POST /auth/mfa/setup
Response 200:
{
  "secret": "JBSWY3DPEBLW64TMMQ======",
  "qr_code": "data:image/png;base64,..."
}
```

---

## 2. LOG INGESTION ENDPOINTS

### 2.1 Submit Logs
```
POST /logs/ingest
Content-Type: application/json

{
  "logs": [
    {
      "timestamp": "2024-01-15T10:30:00Z",
      "source": "firewall",
      "severity": "high",
      "message": "Suspicious activity detected",
      "source_ip": "192.168.1.100",
      "destination_ip": "10.0.0.50"
    }
  ]
}

Response 202:
{
  "status": "accepted",
  "ingestion_id": "uuid",
  "count": 1,
  "message": "Logs queued for processing"
}
```

### 2.2 Get Logs
```
GET /logs?skip=0&limit=20&severity=high&source_ip=192.168.1.100

Response 200:
{
  "total": 150,
  "logs": [
    {
      "id": "uuid",
      "timestamp": "2024-01-15T10:30:00Z",
      "source": "firewall",
      "severity": "high",
      "normalized_data": {...}
    }
  ]
}
```

---

## 3. INCIDENT ENDPOINTS

### 3.1 Create Incident
```
POST /incidents
{
  "title": "Potential DDoS Attack",
  "description": "Multiple connections from single IP",
  "severity": "high",
  "threat_type": "DDoS",
  "source_ip": "192.168.1.100"
}

Response 201:
{
  "id": "uuid",
  "incident_number": 1001,
  "title": "Potential DDoS Attack",
  "status": "open",
  "created_at": "2024-01-15T10:30:00Z"
}
```

### 3.2 Get Incidents
```
GET /incidents?status=open&severity=high&skip=0&limit=20

Response 200:
{
  "total": 45,
  "incidents": [
    {
      "id": "uuid",
      "incident_number": 1001,
      "title": "Potential DDoS Attack",
      "severity": "high",
      "status": "open",
      "threat_score": 8.5,
      "created_at": "2024-01-15T10:30:00Z"
    }
  ]
}
```

### 3.3 Get Incident Details
```
GET /incidents/{incident_id}

Response 200:
{
  "id": "uuid",
  "incident_number": 1001,
  "title": "Potential DDoS Attack",
  "evidence": [
    {
      "type": "log",
      "log_id": "uuid",
      "data": {...}
    }
  ],
  "alerts": [...],
  "timeline": [...]
}
```

### 3.4 Update Incident
```
PATCH /incidents/{incident_id}
{
  "status": "in_progress",
  "assigned_to": "user_uuid"
}

Response 200: (updated incident)
```

### 3.5 Resolve Incident
```
POST /incidents/{incident_id}/resolve
{
  "resolution": "Attacker IP blocked",
  "status": "resolved"
}

Response 200: (updated incident with resolved_at timestamp)
```

---

## 4. THREAT INTELLIGENCE ENDPOINTS

### 4.1 Get Threat Indicators
```
GET /threats/indicators?type=ip&confidence=0.9

Response 200:
{
  "total": 523,
  "indicators": [
    {
      "id": "uuid",
      "type": "ip",
      "value": "192.168.1.100",
      "threat_level": "critical",
      "confidence": 0.95,
      "source": "VirusTotal"
    }
  ]
}
```

### 4.2 Check IP Reputation
```
GET /threats/check-ip/{ip_address}

Response 200:
{
  "ip": "192.168.1.100",
  "is_malicious": true,
  "threat_level": "critical",
  "threat_types": ["botnet", "c2"],
  "sources": ["VirusTotal", "AlienVault"]
}
```

---

## 5. BLOCKING ENDPOINTS

### 5.1 Block IP
```
POST /blocking/block-ip
{
  "ip_address": "192.168.1.100",
  "reason": "Detected C2 communication",
  "duration_minutes": 60,
  "block_level": "global"
}

Response 201:
{
  "id": "uuid",
  "ip": "192.168.1.100",
  "status": "blocking",
  "cloudflare": "success",
  "aws_waf": "success",
  "iptables": "success"
}
```

### 5.2 Get Blocked IPs
```
GET /blocking/blocked-ips?status=active

Response 200:
{
  "total": 45,
  "blocked_ips": [...]
}
```

### 5.3 Unblock IP
```
DELETE /blocking/blocked-ips/{block_id}

Response 200:
{
  "message": "IP unblocked",
  "cloudflare": "success",
  "aws_waf": "success",
  "iptables": "success"
}
```

---

## 6. ANOMALY DETECTION ENDPOINTS

### 6.1 Get Anomalies
```
GET /anomalies?threshold=0.75&skip=0&limit=20

Response 200:
{
  "total": 12,
  "anomalies": [
    {
      "id": "uuid",
      "log_id": "uuid",
      "anomaly_type": "unusual_login",
      "anomaly_score": 0.89,
      "details": {...}
    }
  ]
}
```

### 6.2 Manual Anomaly Check
```
POST /anomalies/check
{
  "log_data": {
    "source_ip": "192.168.1.100",
    "login_time": "02:00:00",
    "location": "new_country"
  }
}

Response 200:
{
  "is_anomalous": true,
  "anomaly_score": 0.87,
  "reasons": ["unusual_time", "new_location"]
}
```

---

## 7. DASHBOARD ENDPOINTS

### 7.1 Get Dashboard Summary
```
GET /dashboard/summary

Response 200:
{
  "active_incidents": 12,
  "total_alerts_today": 456,
  "blocked_ips_count": 34,
  "threat_level": "medium",
  "uptime_percentage": 99.95
}
```

### 7.2 Get Metrics
```
GET /dashboard/metrics?metric=incident_trend&period=7d

Response 200:
{
  "data": [
    {"timestamp": "2024-01-09", "value": 45},
    {"timestamp": "2024-01-10", "value": 52}
  ]
}
```

---

## 8. USER MANAGEMENT ENDPOINTS

### 8.1 Get Users
```
GET /users?skip=0&limit=20

Response 200:
{
  "total": 15,
  "users": [...]
}
```

### 8.2 Create User
```
POST /users
{
  "email": "newuser@example.com",
  "username": "newuser",
  "password": "secure_password",
  "full_name": "New User",
  "role": "analyst"
}

Response 201: (user created)
```

---

## Error Responses

### 400 Bad Request
```json
{
  "error": "Invalid input",
  "details": ["email must be valid"]
}
```

### 401 Unauthorized
```json
{
  "error": "Invalid credentials"
}
```

### 403 Forbidden
```json
{
  "error": "Insufficient permissions"
}
```

### 404 Not Found
```json
{
  "error": "Resource not found"
}
```

### 429 Rate Limited
```json
{
  "error": "Rate limit exceeded",
  "retry_after": 60
}
```

### 500 Server Error
```json
{
  "error": "Internal server error",
  "request_id": "uuid"
}
```

---

## Rate Limiting

- **Default**: 100 requests/minute per user
- **Admin**: 1000 requests/minute
- **Public**: 10 requests/minute

Headers:
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1705324800
```

---

## Pagination

All list endpoints support:
- `skip`: Offset (default: 0)
- `limit`: Page size (default: 20, max: 100)

---

## Versioning

Current API Version: v1
Deprecation notice will be provided 6 months before discontinuation.
