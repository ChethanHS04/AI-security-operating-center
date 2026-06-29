# AI-SOC Threat Detection System - Visual Diagrams & Flows

## 🎯 System Architecture Overview

```
┌───────────────────────────────────────────────────────────────────┐
│                     THREAT DETECTION SYSTEM                       │
├───────────────────────────────────────────────────────────────────┤
│                                                                   │
│  ┌─────────────────────────────────────────────────────────────┐ │
│  │             FRONTEND (React + Vite)                         │ │
│  │            Running: localhost:3000                          │ │
│  ├─────────────────────────────────────────────────────────────┤ │
│  │ Components:                                                 │ │
│  │ ├─ Dashboard         (Real-time threat view)               │ │
│  │ ├─ Incidents         (Incident management)                 │ │
│  │ ├─ Threats/Alerts    (Alert triage)                        │ │
│  │ ├─ Login             (Authentication)                      │ │
│  │ └─ Real-time Updates (WebSocket-ready)                     │ │
│  └─────────────────────────────────────────────────────────────┘ │
│                            ↕ (HTTP/JSON)                         │
│  ┌─────────────────────────────────────────────────────────────┐ │
│  │              BACKEND (FastAPI)                              │ │
│  │            Running: localhost:8000                          │ │
│  ├─────────────────────────────────────────────────────────────┤ │
│  │ API Endpoints:                                              │ │
│  │ ├─ POST   /api/v1/auth/login              (Auth)            │ │
│  │ ├─ GET    /api/v1/incidents               (List)            │ │
│  │ ├─ POST   /api/v1/incidents               (Create)          │ │
│  │ ├─ GET    /api/v1/incidents/{id}          (Detail)          │ │
│  │ ├─ GET    /api/v1/alerts                  (List)            │ │
│  │ ├─ POST   /api/v1/alerts                  (Create)          │ │
│  │ ├─ GET    /api/v1/alerts/{id}             (Detail)          │ │
│  │ └─ GET    /api/v1/stats/overview          (Statistics)      │ │
│  └─────────────────────────────────────────────────────────────┘ │
│                            ↕ (SQL)                               │
│  ┌─────────────────────────────────────────────────────────────┐ │
│  │              DATABASE (SQLite)                              │ │
│  │              File: ai_soc.db                                │ │
│  ├─────────────────────────────────────────────────────────────┤ │
│  │ Tables:                                                     │ │
│  │ ├─ users         (User authentication)                      │ │
│  │ ├─ incidents     (Security incidents)                       │ │
│  │ └─ alerts        (Security alerts)                          │ │
│  └─────────────────────────────────────────────────────────────┘ │
│                                                                   │
└───────────────────────────────────────────────────────────────────┘
```

---

## 🔄 Threat Detection Flow (Current - Manual)

```
┌─────────────────────────────────────────────────────────────────┐
│                   MANUAL THREAT DETECTION FLOW                  │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Step 1: THREAT OCCURS                                          │
│  └─ Example: SSH brute force attack starts                      │
│     └─ 6 failed login attempts in 10 seconds                    │
│                                                                 │
│  Step 2: ANALYST OBSERVES                                       │
│  └─ Analyst opens dashboard                                     │
│     └─ Sees RED incident or gets alert notification             │
│                                                                 │
│  Step 3: ANALYST INVESTIGATES                                   │
│  └─ Reads incident details                                      │
│     ├─ Title: "SSH Brute Force Attack"                          │
│     ├─ Severity: 9.2/10 (CRITICAL)                              │
│     ├─ Source: 203.0.113.45 (China)                             │
│     ├─ Target: prod-db-server                                   │
│     └─ Time: 2025-11-20 14:32:11                                │
│                                                                 │
│  Step 4: ANALYST VERIFIES                                       │
│  └─ Questions to ask:                                           │
│     ├─ Is this a real threat? (YES)                             │
│     ├─ Did attack succeed? (NO - all failed)                    │
│     ├─ Is IP already blocked? (CHECKING)                        │
│     └─ What action to take? (BLOCK + MONITOR)                   │
│                                                                 │
│  Step 5: ANALYST RESPONDS                                       │
│  └─ Manual actions:                                             │
│     ├─ Block IP at firewall                                     │
│     ├─ Enable enhanced monitoring                               │
│     ├─ Review access logs                                       │
│     ├─ Check for lateral movement                               │
│     └─ Update incident status to RESOLVED                       │
│                                                                 │
│  Step 6: INCIDENT CLOSED                                        │
│  └─ Dashboard updated                                           │
│     ├─ Status: RESOLVED                                         │
│     ├─ Timeline: Detected 14:32, Resolved 14:37 (5 min)        │
│     └─ Notes: "Attack blocked, no data accessed"                │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🔍 Detection Engines Comparison

```
┌──────────────────────────────────────────────────────────────────┐
│                      DETECTION ENGINES                            │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│ ┌────────────────────────────────────────────────────────────┐  │
│ │ ENGINE 1: RULE-BASED (If-Then Logic)                       │  │
│ ├────────────────────────────────────────────────────────────┤  │
│ │ How it works:                                              │  │
│ │ IF [Condition] THEN [Action]                              │  │
│ │                                                             │  │
│ │ Example Rule:                                              │  │
│ │ IF failed_logins_count > 5 IN last_5_minutes               │  │
│ │ THEN severity = CRITICAL                                   │  │
│ │      create_incident()                                     │  │
│ │      block_ip()                                            │  │
│ │                                                             │  │
│ │ Speed: < 5 seconds (FAST)                                  │  │
│ │ Accuracy: High (depends on rule quality)                   │  │
│ │ False Positives: Medium (needs tuning)                     │  │
│ │ Status: ⏳ Ready to implement in Phase C.2                 │  │
│ │ Examples: Brute force, privilege escalation                │  │
│ └────────────────────────────────────────────────────────────┘  │
│                                                                  │
│ ┌────────────────────────────────────────────────────────────┐  │
│ │ ENGINE 2: ANOMALY DETECTION (Statistical/ML)               │  │
│ ├────────────────────────────────────────────────────────────┤  │
│ │ How it works:                                              │  │
│ │ 1. Learn normal behavior (baseline)                        │  │
│ │ 2. Calculate expected value (mean)                         │  │
│ │ 3. Check deviation (z-score)                               │  │
│ │ 4. Alert if deviation > threshold                          │  │
│ │                                                             │  │
│ │ Example:                                                   │  │
│ │ Normal: 1 GB/day data transfer                             │  │
│ │ Today: 500 GB (500x increase)                              │  │
│ │ Z-score: 245 (>> threshold of 3)                           │  │
│ │ → CRITICAL alert                                           │  │
│ │                                                             │  │
│ │ Speed: 5-30 minutes (MEDIUM)                               │  │
│ │ Accuracy: Very High (statistical)                          │  │
│ │ False Positives: Low (learned behavior)                    │  │
│ │ Status: ⏳ Ready to implement in Phase C.3                 │  │
│ │ Examples: Data exfil, unusual access patterns              │  │
│ └────────────────────────────────────────────────────────────┘  │
│                                                                  │
│ ┌────────────────────────────────────────────────────────────┐  │
│ │ ENGINE 3: THREAT INTELLIGENCE (Database Lookup)            │  │
│ ├────────────────────────────────────────────────────────────┤  │
│ │ How it works:                                              │  │
│ │ 1. Get indicator (IP, domain, file hash)                   │  │
│ │ 2. Check threat intel database                             │  │
│ │ 3. Return result: Known threat or Unknown                  │  │
│ │                                                             │  │
│ │ Example:                                                   │  │
│ │ File hash: a1b2c3d4e5f6                                    │  │
│ │ Lookup: Found in malware database                          │  │
│ │ Result: Emotet trojan (known malware)                      │  │
│ │ → CRITICAL alert (100% confidence)                         │  │
│ │                                                             │  │
│ │ Speed: < 1 second (VERY FAST)                              │  │
│ │ Accuracy: Very High (exact match)                          │  │
│ │ False Positives: Very Low (maintained database)            │  │
│ │ Status: ⏳ Ready to implement in Phase C.4                 │  │
│ │ Examples: Malware, botnet IPs, C2 domains                  │  │
│ └────────────────────────────────────────────────────────────┘  │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

---

## 📊 Severity Scoring Matrix

```
┌─────────────────────────────────────────────────────────────────┐
│                    SEVERITY SCORING SYSTEM                      │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  Score   │ Color │ Level    │ Response Time  │ Action          │
│  ─────────────────────────────────────────────────────────────  │
│  9-10    │ 🔴    │ CRITICAL │ 0-15 minutes   │ IMMEDIATE       │
│          │       │          │ (NOW)          │ - Block         │
│          │       │          │                │ - Isolate       │
│          │       │          │                │ - Investigate   │
│  ─────────────────────────────────────────────────────────────  │
│  7-8     │ 🟠    │ HIGH     │ 15-60 minutes  │ URGENT          │
│          │       │          │ (1 hour)       │ - Review        │
│          │       │          │                │ - Prepare       │
│          │       │          │                │ - Plan response │
│  ─────────────────────────────────────────────────────────────  │
│  5-6     │ 🟡    │ MEDIUM   │ 1-4 hours      │ IMPORTANT       │
│          │       │          │ (work day)     │ - Review        │
│          │       │          │                │ - Assess        │
│          │       │          │                │ - Schedule      │
│  ─────────────────────────────────────────────────────────────  │
│  0-4     │ 🔵    │ LOW      │ Next day       │ LOW PRIORITY    │
│          │       │          │ (informational)│ - Note          │
│          │       │          │                │ - Monitor       │
│          │       │          │                │ - Archive       │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘

EXAMPLE SCORING:
─────────────────────────────────────────────────────────────────
Brute Force SSH Attack:
├─ Rule match (SSH brute force):       +30 points
├─ International source:               +20 points
├─ Known malicious IP:                 +15 points
├─ Critical asset targeted:            +15 points
├─ Multiple failed attempts:           +10 points
├─ Attack failed (contained):          -15 points
└─ TOTAL SCORE: 75/100                 → SEVERITY 7.5/10 (HIGH)
```

---

## 🎬 Incident Lifecycle State Machine

```
┌──────────────────────────────────────────────────────────────────┐
│                    INCIDENT LIFECYCLE                             │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│                          [START]                                 │
│                            ↓                                     │
│                 ┌──────────────────┐                             │
│                 │  INCIDENT CREATED │ 🔴 RED (CRITICAL)         │
│                 │  (OPEN)           │ 🟠 ORANGE (HIGH)          │
│                 └──────────────────┘ 🟡 YELLOW (MEDIUM)         │
│                    ↓        ↑ (reopen)                           │
│                    │                                             │
│            ┌───────┴────────┐                                    │
│            ↓                ↓                                    │
│       ┌─────────────┐  ┌──────────┐                             │
│       │  VERIFYING  │  │  IGNORED │ (False positive)            │
│       │ (No status  │  │ (Archived)                             │
│       │  change yet)│  └──────────┘                             │
│       └─────────────┘                                           │
│            ↓                                                     │
│       ┌──────────────────┐                                      │
│       │  INVESTIGATING   │ (Analyst is working)                 │
│       │ (INVESTIGATING)  │                                      │
│       └──────────────────┘                                      │
│            ↓                                                     │
│       ┌──────────────────┐                                      │
│       │  CONTAINED       │ (Threat isolated/blocked)            │
│       │ (INVESTIGATING)  │                                      │
│       └──────────────────┘                                      │
│            ↓                                                     │
│       ┌──────────────────┐                                      │
│       │  REMEDIATED      │ (Threat removed)                     │
│       │ (INVESTIGATING)  │                                      │
│       └──────────────────┘                                      │
│            ↓                                                     │
│       ┌──────────────────┐                                      │
│       │  RESOLVED        │ (Investigation complete)             │
│       │ (RESOLVED)       │ (Archived)                           │
│       └──────────────────┘                                      │
│            ↓                                                     │
│                           [END]                                 │
│                                                                  │
│ TIMELINE EXAMPLE (Brute Force):                                 │
│ ───────────────────────────────────────────────────────────────  │
│ 14:32:00 - [START] - Threat detected                            │
│ 14:32:11 - OPEN - Incident created                              │
│ 14:33:45 - INVESTIGATING - Analyst reviewing                    │
│ 14:35:20 - INVESTIGATING - Analyst verifying                    │
│ 14:36:30 - CONTAINED - IP blocked, threat isolated              │
│ 14:37:15 - RESOLVED - All actions complete                      │
│ TOTAL TIME: 5 minutes 15 seconds                                 │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

---

## 📈 Incident Distribution Example

```
┌──────────────────────────────────────────────────────────────────┐
│            CURRENT INCIDENTS IN YOUR SYSTEM                      │
├──────────────────────────────────────────────────────────────────┤
│                                                                  │
│  Total Incidents: 4                                              │
│  ─────────────────────────────────────────────────────────────   │
│                                                                  │
│  🔴 CRITICAL (9.2/10)  ██████ 1 incident  [25%]                │
│     - Brute Force SSH Attack                                    │
│                                                                  │
│  🟠 HIGH (8.1/10)      ██████ 1 incident  [25%]                │
│     - VPN Detected from China                                   │
│                                                                  │
│  🟡 MEDIUM (6.3/10)    ██████ 1 incident  [25%]                │
│     - Database Query Spike                                      │
│                                                                  │
│  🔵 LOW (3.2/10)       ██████ 1 incident  [25%]                │
│     - Policy Violation Notice                                   │
│                                                                  │
│  Status Distribution:                                            │
│  ──────────────────────────────────────────────────────────────  │
│  OPEN:           ████████ 3 incidents [75%]                     │
│  INVESTIGATING:  ██       0 incidents [0%]                      │
│  RESOLVED:       ██████   1 incident  [25%]                     │
│                                                                  │
└──────────────────────────────────────────────────────────────────┘
```

---

## 🔄 Future Detection Flow (Phase C - Automated)

```
┌─────────────────────────────────────────────────────────────────┐
│              AUTOMATED THREAT DETECTION FLOW                    │
│                   (Phase C - Future)                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│  DATA COLLECTION (Real-Time)                                    │
│  ├─ Syslog servers                                              │
│  ├─ Firewall logs                                               │
│  ├─ CloudWatch/Azure logs                                       │
│  ├─ Application logs                                            │
│  └─ Network traffic (NetFlow)                                   │
│          ↓                                                       │
│  ┌──────────────────────────────┐                               │
│  │  LOG INGESTION & PARSING     │ (API: /api/v1/logs/ingest)   │
│  │  ├─ Normalize format          │                              │
│  │  ├─ Extract fields            │                              │
│  │  ├─ Validate data             │                              │
│  │  └─ Store raw events          │                              │
│  └──────────────────────────────┘                               │
│          ↓                                                       │
│  ┌──────────────────────────────┐                               │
│  │  DATA ENRICHMENT             │                               │
│  │  ├─ User context (AD/LDAP)    │                              │
│  │  ├─ Asset info (CMDB)         │                              │
│  │  ├─ Geolocation (IP)          │                              │
│  │  ├─ Historical baseline       │                              │
│  │  └─ Threat context (TI)       │                              │
│  └──────────────────────────────┘                               │
│          ↓ ↓ ↓ ↓ ↓                                             │
│  ┌────────────────────────────────────────────────────────┐    │
│  │    MULTI-ENGINE DETECTION EVALUATION                   │    │
│  ├────────────────────────────────────────────────────────┤    │
│  │                                                        │    │
│  │  ┌──────────────┐         ┌──────────────┐           │    │
│  │  │ RULE ENGINE  │         │ ANOMALY      │           │    │
│  │  │ (< 5 sec)    │ ──────→ │ ENGINE       │           │    │
│  │  │              │         │ (5-30 min)   │           │    │
│  │  └──────────────┘         └──────────────┘           │    │
│  │         ↓                          ↓                 │    │
│  │  ┌──────────────┐         ┌──────────────┐           │    │
│  │  │ THREAT       │         │ CORRELATION  │           │    │
│  │  │ INTEL        │ ──────→ │ ENGINE       │           │    │
│  │  │ (< 1 sec)    │         │ (Real-time)  │           │    │
│  │  └──────────────┘         └──────────────┘           │    │
│  │         ↓                          ↓                 │    │
│  │  ┌──────────────┐                  │                 │    │
│  │  │ ML SCORING   │←─────────────────┘                 │    │
│  │  │ (< 10 sec)   │                                    │    │
│  │  └──────────────┘                                    │    │
│  │         ↓                                             │    │
│  │    DECISION LOGIC                                     │    │
│  │    └─ Score > 7 ? → CREATE INCIDENT                 │    │
│  │    └─ Multiple engines? → ESCALATE                  │    │
│  │    └─ Known threat? → CRITICAL                      │    │
│  │                                                        │    │
│  └────────────────────────────────────────────────────────┘    │
│          ↓ (All engines evaluate simultaneously)                │
│  ┌──────────────────────────────┐                               │
│  │  INCIDENT CREATION           │                               │
│  │  ├─ Title & description       │                              │
│  │  ├─ Severity score (0-10)     │                              │
│  │  ├─ Status: OPEN              │                              │
│  │  ├─ Related events            │                              │
│  │  └─ Confidence level          │                              │
│  └──────────────────────────────┘                               │
│          ↓                                                       │
│  ┌──────────────────────────────┐                               │
│  │  AUTOMATED RESPONSE           │                               │
│  │  ├─ Block IP at firewall      │                              │
│  │  ├─ Enable monitoring         │                              │
│  │  ├─ Create ticket             │                              │
│  │  ├─ Send alert notification   │                              │
│  │  └─ Run playbook              │                              │
│  └──────────────────────────────┘                               │
│          ↓                                                       │
│  ┌──────────────────────────────┐                               │
│  │  DASHBOARD UPDATE             │                               │
│  │  ├─ RED incident appears       │                              │
│  │  ├─ Statistics updated         │                              │
│  │  ├─ Alert notification sent    │                              │
│  │  └─ Real-time for analyst      │                              │
│  └──────────────────────────────┘                               │
│          ↓                                                       │
│  ┌──────────────────────────────┐                               │
│  │  ANALYST REVIEW               │                               │
│  │  ├─ Verify incident (2-3 min) │                              │
│  │  ├─ Confirm actions taken     │                              │
│  │  ├─ Update status             │                              │
│  │  └─ Close incident            │                              │
│  └──────────────────────────────┘                               │
│          ↓                                                       │
│  TOTAL TIME: DETECTION (< 5 sec) + ANALYST REVIEW (2-3 min)    │
│  RESULT: ~3 minutes to fully contained threat                   │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📊 Performance Comparison

```
┌────────────────────────────────────────────────────────────────────┐
│            CURRENT vs FUTURE PERFORMANCE                           │
├────────────────────────────────────────────────────────────────────┤
│                                                                    │
│ METRIC                  │ CURRENT (Phase B) │ FUTURE (Phase C)     │
│ ────────────────────────────────────────────────────────────────   │
│ Time to Detect          │ Manual (5-10 min)│ Automatic (<5 sec)    │
│ Detection Method        │ Manual review    │ 5 parallel engines    │
│ False Positive Rate     │ N/A              │ 5-10%                 │
│ True Positive Rate      │ ~70%             │ 90-95%                │
│ Response Time           │ 5-10 minutes     │ 2-5 minutes           │
│ Automation Level        │ 0%               │ 70%                   │
│ Cost per Incident       │ ~$500 (analyst)  │ ~$200 (auto + analyst)│
│ Analysts Required       │ 10 (for 100 daily│ 3 (for 100 daily     │
│                         │  incidents)      │  incidents)           │
│ System Scalability      │ Limited by staff │ Scales with rules/ML  │
│ Detection Accuracy      │ Human dependent  │ Engine dependent      │
│                                                                    │
└────────────────────────────────────────────────────────────────────┘
```

---

## 🎯 Implementation Timeline

```
┌────────────────────────────────────────────────────────────────────┐
│              IMPLEMENTATION ROADMAP                                │
├────────────────────────────────────────────────────────────────────┤
│                                                                    │
│  WEEK 1-2: Phase B ✅ COMPLETE                                    │
│  ├─ Frontend dashboard: DONE                                      │
│  ├─ Backend API: DONE                                             │
│  ├─ Database: DONE                                                │
│  ├─ Manual incidents: DONE                                        │
│  └─ Real-time updates: DONE                                       │
│                                                                    │
│  WEEK 3-4: Phase C.1 - Log Ingestion 🔲                           │
│  ├─ POST /api/v1/logs/ingest endpoint                             │
│  ├─ Parse multiple formats (Syslog, CEF, JSON)                    │
│  ├─ Normalize and store logs                                      │
│  └─ Create log viewer in dashboard                                │
│                                                                    │
│  WEEK 5-6: Phase C.2 - Rule Engine 🔲                             │
│  ├─ Pre-defined rules (50+ rules)                                 │
│  ├─ Real-time rule evaluation                                     │
│  ├─ Auto-create incidents on match                                │
│  └─ Rule management UI                                            │
│                                                                    │
│  WEEK 7-8: Phase C.3 - Anomaly Detection 🔲                       │
│  ├─ Baseline learning (7-30 day history)                          │
│  ├─ Statistical anomaly detection                                 │
│  ├─ ML model training                                             │
│  └─ Auto-scale thresholds                                         │
│                                                                    │
│  WEEK 9: Phase C.4 - Threat Intelligence 🔲                       │
│  ├─ Malware hash database                                         │
│  ├─ Malicious IP/domain lists                                     │
│  ├─ Auto-update threat feeds                                      │
│  └─ Matching algorithm                                            │
│                                                                    │
│  WEEK 10: Phase C.5 - Correlation Engine 🔲                       │
│  ├─ Event linking logic                                           │
│  ├─ Incident grouping                                             │
│  ├─ Deduplication                                                 │
│  └─ Escalation triggers                                           │
│                                                                    │
│  WEEK 11-12: Phase E - Automated Response 🔲                      │
│  ├─ Playbook engine                                               │
│  ├─ Auto-remediation actions                                      │
│  ├─ Integration with firewalls/EDR                                │
│  └─ Notification system                                           │
│                                                                    │
│  ESTIMATED TOTAL: 12 weeks (3 months)                             │
│  Full automation enabled: Q4 2025 / Q1 2026                       │
│                                                                    │
└────────────────────────────────────────────────────────────────────┘
```

---

## Summary

Your system architecture consists of:
- **Frontend**: Real-time threat visualization
- **Backend**: Threat detection logic and API
- **Database**: Persistent incident/alert storage
- **Detection**: Currently manual, ready for automation

**Current capabilities**: Manual incident creation and tracking
**Future capabilities**: Automated detection across 5 parallel engines
**Timeline**: 3 months to full automation

Ready to proceed with Phase C implementation?
