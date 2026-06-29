# AI-SOC Threat Detection System - Comprehensive Guide

## Table of Contents
1. [System Architecture](#system-architecture)
2. [Threat Detection Mechanisms](#threat-detection-mechanisms)
3. [How Suspicious Activity is Detected](#how-suspicious-activity-is-detected)
4. [Incident Classification](#incident-classification)
5. [Manual Detection Process](#manual-detection-process)
6. [Real-time vs Batch Detection](#real-time-vs-batch-detection)
7. [Detection Flow Diagram](#detection-flow-diagram)
8. [Implementation Examples](#implementation-examples)

---

## System Architecture

### Three-Layer Detection System

```
┌─────────────────────────────────────────────────────────┐
│                    FRONTEND (React)                      │
│           User Interface for Detection & Response         │
│  - Dashboard with real-time threat visualization         │
│  - Manual incident creation and management               │
│  - Alert triage and incident assignment                  │
└─────────────────────────────────────────────────────────┘
                            ↑↓
┌─────────────────────────────────────────────────────────┐
│                   BACKEND (FastAPI)                      │
│          Core Business Logic & Data Management           │
│  - API endpoints for CRUD operations                     │
│  - Authentication & Authorization                       │
│  - Database models: User, Incident, Alert                │
│  - Integration point for detection engines               │
└─────────────────────────────────────────────────────────┘
                            ↑↓
┌─────────────────────────────────────────────────────────┐
│              DATA SOURCES (Input Channels)               │
│  - Log Aggregation (Syslog, CloudWatch, Splunk)         │
│  - Network Traffic (Netflow, Zeek, Suricata)            │
│  - Firewall Events (Palo Alto, Fortinet, Cisco ASA)     │
│  - Cloud Events (AWS CloudTrail, Azure Audit Logs)      │
│  - Host-based (Osquery, Auditbeat, EDR agents)          │
│  - Threat Intelligence Feeds (OSINT, vendor feeds)      │
└─────────────────────────────────────────────────────────┘
```

---

## Threat Detection Mechanisms

### 1. **Rule-Based Detection** (Deterministic)
Detection based on predefined rules and signatures.

**Example Rules:**
```
RULE: Brute Force SSH Attack
CONDITION: > 5 failed login attempts from same IP in < 5 minutes
SEVERITY: HIGH
ACTION: Block IP, Create Incident, Alert SOC Team

RULE: Unusual Outbound Port
CONDITION: Connection to non-standard ports (>50000) on external IP
SEVERITY: MEDIUM
ACTION: Log Alert, Flag for Review

RULE: Admin Access Outside Business Hours
CONDITION: Admin login between 22:00-06:00 on non-business days
SEVERITY: MEDIUM
ACTION: Alert, Notify Admin
```

### 2. **Anomaly Detection** (Statistical/ML-Based)
Detection based on deviation from normal behavior patterns.

**Example Anomalies:**
```
ANOMALY: Data Volume Spike
- Normal: 5GB/hour data transfer
- Detected: 150GB/hour (30x increase)
- Action: Create MEDIUM severity incident

ANOMALY: Unusual Login Location
- Normal: User logs in from office (New York)
- Detected: Same user login from China (impossible travel time)
- Action: Create HIGH severity incident, verify MFA

ANOMALY: Database Query Pattern Change
- Normal: 100 queries/hour from app server
- Detected: 50,000 queries/hour (500x spike)
- Action: Create CRITICAL incident, check for data exfiltration
```

### 3. **Behavioral Analysis**
Detection based on user/entity behavior patterns.

**Example Behaviors:**
```
BEHAVIOR: Privilege Escalation Attempt
- User normally runs 2 sudo commands/month
- Detected: 150 sudo commands in 1 hour
- Context: During off-hours, unusual commands
- Action: Create CRITICAL incident

BEHAVIOR: Lateral Movement
- Normal: User accesses 3 specific servers
- Detected: User accessing 20 new servers in 30 minutes
- Pattern: Reconnaissance pattern detected
- Action: Create HIGH incident, isolate user account

BEHAVIOR: Resource Hoarding
- Normal: Process uses 500MB memory
- Detected: Process using 16GB memory, spawning 1000 child processes
- Context: Crypto mining or botnet activity suspected
- Action: Create CRITICAL incident, kill process
```

### 4. **Threat Intelligence Matching**
Detection by comparing against known threats.

**Example Matches:**
```
THREAT INTEL MATCH: Known Malware Hash
- File Hash: a1b2c3d4e5f6...
- Known as: Emotet trojan (C2 malware)
- Severity: CRITICAL
- Action: Quarantine file, Create incident, Block process

THREAT INTEL MATCH: C2 Domain
- Domain: malicious.example.com (known C2 server)
- Outbound connection detected from server-prod-01
- Severity: CRITICAL
- Action: Block domain, Create incident, Check for data loss

THREAT INTEL MATCH: Malicious IP
- IP: 192.0.2.1 (known botnet IP, seen in 47 intrusions)
- Inbound connection attempts: 2,340 in 1 hour
- Severity: CRITICAL
- Action: Block IP, Create incident, Check for compromise
```

---

## How Suspicious Activity is Detected

### Detection Flow (Step-by-Step)

```
1. DATA COLLECTION
   ├─ Log sources send events to backend
   ├─ Events arrive at /api/v1/logs/ingest endpoint
   ├─ Events are parsed and normalized
   └─ Events stored in database with timestamp

2. ENRICHMENT & CONTEXT
   ├─ Add user information (username, role, department)
   ├─ Add asset information (hostname, IP, business unit)
   ├─ Add threat intelligence (known IPs, domains, hashes)
   ├─ Add geographic context (IP geolocation, time zones)
   └─ Add historical context (baseline behavior)

3. DETECTION ENGINE
   ├─ Rule Engine: Check against 100+ detection rules
   ├─ Anomaly Engine: Compare to baseline behavior
   ├─ Correlation Engine: Link related events
   ├─ ML Engine: Score risk based on patterns
   └─ TI Engine: Match against threat feeds

4. ALERT GENERATION
   ├─ If detection match: Create ALERT
   ├─ Calculate severity (LOW, MEDIUM, HIGH, CRITICAL)
   ├─ Determine alert type (vpn_detection, privilege_escalation, etc)
   ├─ Store alert in database
   └─ Push notification to frontend

5. INCIDENT CREATION
   ├─ If alert severity HIGH/CRITICAL: Create INCIDENT
   ├─ Group related alerts into single incident
   ├─ Assign severity score (0-10)
   ├─ Set status (OPEN, INVESTIGATING, RESOLVED)
   └─ Notify SOC team

6. ANALYST RESPONSE
   ├─ Review incident in dashboard
   ├─ Examine related logs and events
   ├─ Determine if true positive or false positive
   ├─ Take action (block, isolate, remediate)
   └─ Update incident status and add notes
```

### Real-World Detection Example

**Scenario: Brute Force SSH Attack Detection**

```
TIME: 2025-11-20 14:32:00

STEP 1: Events Arrive
├─ 14:32:01 - SSH login failed: root@192.168.1.100 from 203.0.113.45
├─ 14:32:03 - SSH login failed: root@192.168.1.100 from 203.0.113.45
├─ 14:32:05 - SSH login failed: admin@192.168.1.100 from 203.0.113.45
├─ 14:32:07 - SSH login failed: administrator@192.168.1.100 from 203.0.113.45
├─ 14:32:09 - SSH login failed: user@192.168.1.100 from 203.0.113.45
└─ 14:32:11 - SSH login failed: oracle@192.168.1.100 from 203.0.113.45

STEP 2: Rule Evaluation
Rule: "Brute Force SSH Attack"
Condition: > 5 failed logins in < 5 minutes from same source
Result: ✓ MATCH (6 failed attempts in 10 seconds)

STEP 3: Enrichment
├─ Source IP 203.0.113.45 → GeoIP: China, Beijing
├─ Source IP → Threat Intel: Known in botnet C2 list
├─ Target Server → Asset: Critical production database
├─ Target Server → Business Unit: Finance
└─ Attack Pattern → Classification: Known brute force tool (Hydra)

STEP 4: Alert Creation
┌─────────────────────────────────────┐
│ ALERT CREATED                       │
│ ─────────────────────────────────── │
│ Type: Brute Force Attack            │
│ Severity: CRITICAL                  │
│ Source IP: 203.0.113.45 (China)     │
│ Target: 192.168.1.100 (prod-db)     │
│ Attempts: 6 in 10 seconds           │
│ Confidence: 99%                     │
│ Time: 2025-11-20 14:32:11           │
└─────────────────────────────────────┘

STEP 5: Incident Creation
┌─────────────────────────────────────┐
│ INCIDENT CREATED                    │
│ ─────────────────────────────────── │
│ Title: Brute Force SSH Attack       │
│ Severity: CRITICAL (9.2/10)         │
│ Status: OPEN                        │
│ Description: 6 failed SSH login     │
│ attempts from China to prod-db      │
│ Assigned to: SOC Team on-call       │
│ Time Created: 2025-11-20 14:32:11   │
└─────────────────────────────────────┘

STEP 6: Immediate Actions (Automated)
├─ ✓ IP 203.0.113.45 added to firewall block list
├─ ✓ SSH port rate limiting enabled on target server
├─ ✓ Additional monitoring activated
├─ ✓ Incident notification sent to SOC team
└─ ✓ Alert displayed on dashboard with RED status

STEP 7: SOC Team Response (Manual)
├─ 14:33:45 - Analyst reviews incident
├─ 14:34:20 - Confirms legitimate brute force attack
├─ 14:34:45 - Checks for successful penetrations (none found)
├─ 14:35:10 - Updates firewall rule to permanent block
├─ 14:36:00 - Creates ticket for password policy review
└─ 14:36:30 - Closes incident with status "RESOLVED"
```

---

## Incident Classification

### Severity Levels

| Level | Color | Response Time | Examples | Score |
|-------|-------|---|---|---|
| **CRITICAL** | 🔴 Red | 0-15 min | Ransomware, Data exfil, Privilege escalation | 8.0-10.0 |
| **HIGH** | 🟠 Orange | 15-60 min | Brute force, Malware, Anomalous behavior | 6.0-7.9 |
| **MEDIUM** | 🟡 Yellow | 1-4 hours | Suspicious logins, Policy violations | 4.0-5.9 |
| **LOW** | 🔵 Blue | Next day | Informational, Configuration changes | 0.0-3.9 |

### Incident Status

```
OPEN
 ├─→ INVESTIGATING (analyst is looking)
 ├─→ CONTAINED (threat isolated)
 ├─→ REMEDIATED (threat removed)
 └─→ RESOLVED (case closed, lessons learned)
```

### Alert Types (Current System)

```
1. vpn_detection        - User accessing from VPN
2. tor_detection        - TOR network usage detected
3. privilege_escalation - Sudo/admin access attempt
4. database_anomaly     - Unusual database queries
5. brute_force          - Multiple failed logins
6. malware_detected     - Malicious file found
7. data_exfiltration    - Large data transfer detected
8. policy_violation     - Policy breach detected
9. unusual_traffic      - Abnormal network behavior
10. crypto_mining       - Resource hogging detected
```

---

## Manual Detection Process

### How Analysts Manually Detect Threats

#### Method 1: Dashboard Monitoring
```
ANALYST WORKFLOW:
1. Opens AI-SOC Dashboard
2. Reviews StatCards showing:
   - Total Incidents: 4
   - Open Incidents: 3
   - Critical Incidents: 1
   - Total Alerts: 4
   - Unread Alerts: 4

3. Examines Recent Incidents panel:
   - Title: "Brute Force Attack Detected"
   - Severity: 🔴 CRITICAL
   - Status: OPEN
   - Threat Score: 9.2/10

4. Clicks on incident for details:
   - Full description
   - Related alerts (6 failed SSH attempts)
   - Affected assets
   - Timeline of events

5. Takes action:
   - Block IP in firewall
   - Reset credentials
   - Enable 2FA
   - Update incident status
```

#### Method 2: Alerts Triage
```
ALERT TRIAGE WORKFLOW:
1. Navigate to /threats page (Threat Intelligence)
2. View all current alerts in table:
   Type       | Severity | Source    | Description
   ─────────────────────────────────────────────
   VPN        | MEDIUM   | Network   | User in China
   TOR        | HIGH     | Firewall  | TOR exit node detected
   Priv Esca  | HIGH     | System    | Sudo attempt by service account
   DB Query   | MEDIUM   | Database  | 50k queries from app tier

3. Evaluate each alert:
   - Is this user supposed to be in China? (check calendar/request)
   - Is TOR access allowed? (check policy)
   - Should service account run sudo? (check automation rules)
   - Are database queries legitimate? (check query logs)

4. Classify alert:
   - TRUE POSITIVE: Legitimate threat, create incident
   - FALSE POSITIVE: Expected activity, whitelist rule
   - UNKNOWN: Need more investigation, escalate
```

#### Method 3: Incident Investigation
```
INCIDENT INVESTIGATION WORKFLOW:
1. Open /incidents page
2. Review incident list:
   Incident #1001: "Brute Force Attack Detected"
   Status: OPEN
   Severity: 🔴 CRITICAL (9.2/10)
   Created: 2025-11-20 14:32:11

3. Click incident to view details:
   ├─ Source IP: 203.0.113.45
   ├─ Target: 192.168.1.100 (prod-db)
   ├─ Failed attempts: 6
   ├─ Time window: 10 seconds
   ├─ Geolocation: Beijing, China
   ├─ Threat intel: Known botnet C2
   └─ Related alerts: 1

4. Manual Investigation:
   ├─ Check historical: Any legitimate connections from this IP? (NO)
   ├─ Check target: Why is prod-db exposed to SSH? (MISCONFIGURATION)
   ├─ Check logs: Any successful intrusions? (NO, all failed)
   ├─ Check firewall: Is IP already blocked? (NO, added now)
   └─ Check access logs: Any privilege escalation? (NO)

5. Remediation:
   ├─ Block source IP in firewall (PERMANENT)
   ├─ Restrict SSH access to prod-db (bastion host only)
   ├─ Update SSH config (fail2ban rule)
   ├─ Enable MFA for critical servers
   ├─ Review SSH keys (remove weak keys)
   └─ Run vulnerability scan on prod-db

6. Close Incident:
   ├─ Status: RESOLVED
   ├─ Root Cause: Misconfigured SSH exposure
   ├─ Lessons Learned: SSH should never be exposed to internet
   ├─ Follow-up: Update security baseline
   └─ Timeline: Detected 2:32 PM → Resolved 4:36 PM (2 hours 4 min)
```

---

## Real-time vs Batch Detection

### Real-Time Detection (Immediate)
```
EVENT → DETECTION ENGINE → ALERT (< 5 seconds)

Example: Brute Force Attack
- SSH failed login #1 → Logged
- SSH failed login #2 → Logged
- SSH failed login #3 → Logged
- SSH failed login #4 → Logged
- SSH failed login #5 → Rule triggered! ALERT CREATED immediately
  (Analyst sees red alert in dashboard within seconds)

Advantages:
✓ Immediate response to active attacks
✓ Prevents successful intrusion
✓ Minimizes damage window
```

### Batch/Scheduled Detection (Periodic)
```
BATCH JOB (runs every 5 minutes):
  1. Retrieve last 5 minutes of logs
  2. Analyze patterns (data exfiltration, anomalies)
  3. Compare to baseline behavior
  4. Generate correlation rules
  5. Create incidents if patterns match
  6. Update threat scores

Example: Data Exfiltration Detection
- 00:00-00:05: 100 MB transfer (normal)
- 00:05-00:10: 500 MB transfer (normal)
- 00:10-00:15: 5 GB transfer ← SPIKE DETECTED
  Daily average: 1 GB/day = 0.7 MB/min × 5 min = 3.5 MB
  Detected: 5 GB in 5 min = 1 GB/min (1,400x normal)
  Severity: CRITICAL
  Incident created

Advantages:
✓ Detects slow/gradual threats
✓ Analyzes complex patterns
✓ Less resource intensive than real-time
```

---

## Detection Flow Diagram

```
┌──────────────────────────────────────────────────────────────┐
│                    EVENT ARRIVES                             │
│  (SSH Login, Network Connection, File Access, etc.)          │
└──────────────────────────────────────────────────────────────┘
                             ↓
┌──────────────────────────────────────────────────────────────┐
│              STEP 1: LOG COLLECTION & PARSING                │
│  - Normalize format                                          │
│  - Extract fields (timestamp, source, action, result)        │
│  - Validate data integrity                                   │
└──────────────────────────────────────────────────────────────┘
                             ↓
┌──────────────────────────────────────────────────────────────┐
│              STEP 2: DATA ENRICHMENT                          │
│  - Look up user in directory (name, role, department)        │
│  - Look up asset (hostname, IP, criticality)                 │
│  - Query threat intelligence (IP reputation, hash, domain)   │
│  - Add geolocation context                                   │
│  - Retrieve historical baselines                             │
└──────────────────────────────────────────────────────────────┘
                             ↓
┌──────────────────────────────────────────────────────────────┐
│            STEP 3: MULTI-ENGINE DETECTION                    │
│                                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │ RULE ENGINE: Check 100+ detection rules             │    │
│  │ Result: Brute Force Rule MATCHED ✓                  │    │
│  └─────────────────────────────────────────────────────┘    │
│               ↓                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │ ANOMALY ENGINE: Compare to baseline                 │    │
│  │ Result: 1000x deviation from normal ✓               │    │
│  └─────────────────────────────────────────────────────┘    │
│               ↓                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │ CORRELATION ENGINE: Link related events             │    │
│  │ Result: 6 attempts from same source in 10 sec ✓     │    │
│  └─────────────────────────────────────────────────────┘    │
│               ↓                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │ THREAT INTEL ENGINE: Match known threats            │    │
│  │ Result: Source IP in botnet database ✓              │    │
│  └─────────────────────────────────────────────────────┘    │
│               ↓                                              │
│  ┌─────────────────────────────────────────────────────┐    │
│  │ ML ENGINE: Risk scoring                             │    │
│  │ Result: 9.2/10 confidence this is attack ✓          │    │
│  └─────────────────────────────────────────────────────┘    │
│                                                              │
│  FINAL DECISION: 5/5 engines detected threat                │
│  → THREAT CONFIRMED                                         │
└──────────────────────────────────────────────────────────────┘
                             ↓
┌──────────────────────────────────────────────────────────────┐
│            STEP 4: ALERT GENERATION                          │
│  ┌────────────────────────────────────────────────────┐     │
│  │ ALERT CREATED                                      │     │
│  │ ─────────────────────────────────────────────────  │     │
│  │ Alert ID: ALR-2025-11-20-00042                     │     │
│  │ Type: brute_force                                  │     │
│  │ Severity: CRITICAL                                │     │
│  │ Source: 203.0.113.45 (Beijing, China)             │     │
│  │ Target: 192.168.1.100 (prod-db server)            │     │
│  │ Description: 6 failed SSH logins in 10 seconds     │     │
│  │ Timestamp: 2025-11-20 14:32:11                     │     │
│  │ Confidence: 92%                                    │     │
│  │ Status: NEW (unread)                               │     │
│  └────────────────────────────────────────────────────┘     │
└──────────────────────────────────────────────────────────────┘
                             ↓
┌──────────────────────────────────────────────────────────────┐
│         STEP 5: INCIDENT CREATION (if severity HIGH+)        │
│  ┌────────────────────────────────────────────────────┐     │
│  │ INCIDENT CREATED                                   │     │
│  │ ─────────────────────────────────────────────────  │     │
│  │ Incident ID: INC-2025-11-20-1043                   │     │
│  │ Title: Brute Force SSH Attack Detected             │     │
│  │ Severity: 🔴 CRITICAL (9.2/10)                     │     │
│  │ Status: OPEN                                       │     │
│  │ Related Alerts: 1                                  │     │
│  │ Created: 2025-11-20 14:32:11                       │     │
│  │ Assigned to: SOC Team (on-call)                    │     │
│  └────────────────────────────────────────────────────┘     │
└──────────────────────────────────────────────────────────────┘
                             ↓
┌──────────────────────────────────────────────────────────────┐
│         STEP 6: NOTIFICATION & VISUALIZATION                 │
│  ├─ Push notification to SOC team phone/email                │
│  ├─ Incident appears on Dashboard (RED, top priority)        │
│  ├─ Incident appears in /incidents list (sorted by severity) │
│  ├─ Alert appears in /threats list (Threat Intel page)       │
│  └─ Real-time bell icon shows unread count                   │
└──────────────────────────────────────────────────────────────┘
                             ↓
┌──────────────────────────────────────────────────────────────┐
│      STEP 7: AUTOMATED RESPONSE (Optional)                   │
│  ├─ Block source IP at firewall (if configured)              │
│  ├─ Enable enhanced logging on target                        │
│  ├─ Create ticket in incident management system              │
│  ├─ Send Slack/Teams notification to security channel        │
│  └─ Trigger playbook for auto-remediation                    │
└──────────────────────────────────────────────────────────────┘
                             ↓
┌──────────────────────────────────────────────────────────────┐
│         STEP 8: ANALYST RESPONSE (Manual)                    │
│  ├─ 2:33 PM: Analyst logs into AI-SOC dashboard              │
│  ├─ 2:34 PM: Sees new CRITICAL incident (RED)                │
│  ├─ 2:35 PM: Reviews incident details and related logs       │
│  ├─ 2:36 PM: Confirms true positive (legitimate attack)      │
│  ├─ 2:37 PM: Takes remediation actions:                      │
│  │           - Confirms IP blocked in firewall               │
│  │           - Checks for other intrusion attempts           │
│  │           - Updates firewall rules to permanent block      │
│  │           - Enables additional monitoring                 │
│  ├─ 2:38 PM: Updates incident status to CONTAINED            │
│  ├─ 2:40 PM: Adds note: "Attack blocked, no compromise"      │
│  ├─ 2:45 PM: Creates follow-up ticket for hardening          │
│  ├─ 2:50 PM: Closes incident with status RESOLVED            │
│  └─ Total response time: 18 minutes                           │
└──────────────────────────────────────────────────────────────┘
```

---

## Implementation Examples

### Example 1: Rule-Based Detection Implementation
```python
# Backend detection rule engine (pseudo-code)

class BruteForceDetector:
    def __init__(self):
        self.failed_attempts = {}  # IP -> [(timestamp, username), ...]
        self.threshold = 5  # attempts
        self.window = 300  # 5 minutes in seconds
    
    def process_ssh_event(self, event):
        """Process SSH login event"""
        if event['result'] == 'failed':
            ip = event['source_ip']
            timestamp = event['timestamp']
            username = event['username']
            
            # Add to tracking
            if ip not in self.failed_attempts:
                self.failed_attempts[ip] = []
            self.failed_attempts[ip].append((timestamp, username))
            
            # Check if threshold exceeded
            recent = [
                t for t, u in self.failed_attempts[ip]
                if (timestamp - t) < self.window
            ]
            
            if len(recent) >= self.threshold:
                # BRUTE FORCE DETECTED!
                return self.create_incident(
                    title="Brute Force SSH Attack",
                    severity="CRITICAL",
                    source_ip=ip,
                    attempts=len(recent),
                    targets=set(u for t, u in recent)
                )
```

### Example 2: Anomaly Detection Implementation
```python
# Anomaly detection using baseline comparison

class AnomalyDetector:
    def __init__(self):
        self.baselines = {}  # metric -> stats
    
    def learn_baseline(self, metric_name, values):
        """Learn normal behavior pattern"""
        import statistics
        self.baselines[metric_name] = {
            'mean': statistics.mean(values),
            'stdev': statistics.stdev(values),
            'min': min(values),
            'max': max(values),
        }
    
    def is_anomaly(self, metric_name, value, threshold=3):
        """Detect if value is anomalous"""
        if metric_name not in self.baselines:
            return False
        
        baseline = self.baselines[metric_name]
        mean = baseline['mean']
        stdev = baseline['stdev']
        
        # Z-score: how many standard deviations from mean?
        if stdev == 0:
            return False
        
        z_score = abs((value - mean) / stdev)
        
        if z_score > threshold:
            # ANOMALY DETECTED!
            deviation = ((value - mean) / mean) * 100
            return {
                'anomaly': True,
                'z_score': z_score,
                'expected': mean,
                'detected': value,
                'deviation_pct': deviation
            }
        
        return {'anomaly': False}

# Example usage:
detector = AnomalyDetector()
detector.learn_baseline('data_transfer_bytes', [1e9, 1.2e9, 900e6, 1.1e9])  # 1GB normal
result = detector.is_anomaly('data_transfer_bytes', 150e9)  # 150GB detected
# result: {'anomaly': True, 'z_score': 45.2, 'deviation_pct': 13500%}
```

### Example 3: Correlation Engine
```python
# Correlate related events into single incident

class CorrelationEngine:
    def correlate_events(self, events, time_window=60):
        """Group related events"""
        incidents = []
        processed = set()
        
        for event in events:
            if event['id'] in processed:
                continue
            
            # Find related events within time window
            related = [
                e for e in events
                if (abs(e['timestamp'] - event['timestamp']) < time_window and
                    e['source_ip'] == event['source_ip'] and
                    e['event_type'] in ['login_failed', 'ssh_attempt'])
            ]
            
            if len(related) >= 5:
                # Correlated incident: Multiple failed logins from same source
                incidents.append({
                    'type': 'brute_force',
                    'severity': 'CRITICAL',
                    'count': len(related),
                    'events': related,
                    'primary_event': event
                })
                
                # Mark all as processed
                for e in related:
                    processed.add(e['id'])
        
        return incidents
```

---

## Current System Detection Capabilities

### Currently Implemented

✅ **Manual Creation**: Analysts can manually create incidents/alerts
✅ **Severity Scoring**: Incidents scored 0-10 based on severity
✅ **Status Tracking**: Track through OPEN → INVESTIGATING → RESOLVED
✅ **Real-time Dashboard**: Live view of incidents and alerts
✅ **Database Storage**: All incidents/alerts persisted

### Ready to Implement

🔲 **Automated Log Ingestion**: Accept logs from various sources
🔲 **Rule Engine**: Pre-defined detection rules
🔲 **Anomaly Detection**: ML-based behavior analysis
🔲 **Correlation Engine**: Link related events
🔲 **Threat Intelligence**: Match against known threats
🔲 **Automated Response**: Auto-block, auto-remediate
🔲 **Playbook Engine**: Automated response workflows

---

## Next Steps for Full Detection System

To complete the threat detection system, we need to implement:

1. **Log Ingestion API** (`POST /api/v1/logs/ingest`)
   - Accept logs from Syslog, CloudWatch, Splunk, etc.
   - Parse and normalize different log formats
   - Store raw logs in database

2. **Detection Rules Engine**
   - Define 50+ detection rules
   - Run rules against incoming logs
   - Generate alerts when rules match

3. **Anomaly Detection Module**
   - Establish baselines for user/host behavior
   - Detect statistical anomalies
   - Machine learning models for pattern recognition

4. **Correlation Engine**
   - Link related alerts into incidents
   - Escalate severity when multiple alerts correlate
   - Suppress noisy alerts

5. **Threat Intelligence Integration**
   - Connect to threat feeds (OSINT, vendor feeds)
   - Match IPs/domains/hashes against threat databases
   - Auto-block known malicious indicators

6. **Playbook Engine**
   - Define response workflows
   - Auto-execute remediation actions
   - Integrate with external systems (firewall, EDR, etc.)

---

## Summary

The AI-SOC system currently supports:
1. **Manual threat detection** - Analysts review and create incidents
2. **Dashboard visualization** - Real-time status of all threats
3. **Incident lifecycle** - Track from detection to resolution
4. **Alert management** - Categorize and prioritize threats

To enable **automated threat detection**, the next phase should implement:
- Automated log ingestion and parsing
- Rule-based detection engine
- ML-based anomaly detection
- Event correlation and deduplication
- Threat intelligence matching
- Automated response and remediation

This would transform the system from a **manual review tool** to a **fully automated threat detection and response platform**.
