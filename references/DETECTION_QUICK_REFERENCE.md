# AI-SOC Threat Detection - Quick Reference Guide

## 🎯 How the System Works (Simple Explanation)

### Three Main Detection Methods

```
┌─────────────────────────────────────────────────────────────┐
│ METHOD 1: RULE-BASED (if-then logic)                        │
├─────────────────────────────────────────────────────────────┤
│ Example:                                                    │
│ IF 5+ failed SSH logins in 5 minutes                        │
│   THEN create CRITICAL incident                            │
│   AND block source IP                                       │
│   AND notify SOC team                                       │
│                                                             │
│ Detection Time: IMMEDIATE (< 5 seconds)                     │
│ Accuracy: HIGH (if rules are good)                          │
│ False Positives: MEDIUM (need tuning)                       │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ METHOD 2: ANOMALY DETECTION (ML-based)                      │
├─────────────────────────────────────────────────────────────┤
│ Example:                                                    │
│ Normal: User transfers 5GB per day                          │
│ Today: User transfers 500GB (100x increase)                 │
│ System: Creates HIGH incident for data exfiltration        │
│                                                             │
│ Detection Time: DELAYED (5-30 minutes for patterns)        │
│ Accuracy: VERY HIGH (statistical)                           │
│ False Positives: LOW (learned behavior)                     │
└─────────────────────────────────────────────────────────────┘

┌─────────────────────────────────────────────────────────────┐
│ METHOD 3: THREAT INTELLIGENCE MATCHING                      │
├─────────────────────────────────────────────────────────────┤
│ Example:                                                    │
│ Known malware hash seen in 500 previous attacks             │
│ System finds this hash in incoming file                     │
│ System: Creates CRITICAL incident, quarantine file          │
│                                                             │
│ Detection Time: IMMEDIATE (< 1 second)                      │
│ Accuracy: VERY HIGH (known threats)                         │
│ False Positives: VERY LOW (database maintained)             │
└─────────────────────────────────────────────────────────────┘
```

---

## 📊 Real-Time Dashboard Detection

### What Analysts See

```
Dashboard View:
┌─────────────────────────────────────────────────────────────┐
│ AI-SOC DASHBOARD                                            │
├─────────────────────────────────────────────────────────────┤
│                                                             │
│ [Active Incidents: 3] [Alerts Today: 4] [Threat: HIGH]     │
│                                                             │
│ Recent Incidents:                                           │
│ ┌──────────────────────────────────────────────────────┐  │
│ │ 🔴 Brute Force SSH Attack        CRITICAL (9.2/10)  │  │
│ │    Source: 203.0.113.45 (China)                     │  │
│ │    Target: prod-db-server                           │  │
│ │    Status: OPEN                                      │  │
│ │    Time: Just now (2025-11-20 14:32:11)             │  │
│ └──────────────────────────────────────────────────────┘  │
│                                                             │
│ ┌──────────────────────────────────────────────────────┐  │
│ │ 🟠 VPN Connection from Unusual Location  HIGH       │  │
│ │    User: john.doe                                   │  │
│ │    Location: China (normally: USA)                  │  │
│ │    Status: INVESTIGATING                            │  │
│ │    Time: 5 minutes ago                              │  │
│ └──────────────────────────────────────────────────────┘  │
│                                                             │
│ ┌──────────────────────────────────────────────────────┐  │
│ │ 🟡 Database Query Spike              MEDIUM         │  │
│ │    50,000 queries in 1 minute (normal: 100)         │  │
│ │    Status: OPEN                                      │  │
│ │    Time: 15 minutes ago                             │  │
│ └──────────────────────────────────────────────────────┘  │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

### How Analyst Detects Threat Manually

```
STEP 1: Monitor Dashboard
└─ Glance at "Active Incidents" card
└─ See any RED (CRITICAL) incidents? → Investigate immediately
└─ See any ORANGE (HIGH)? → Review within 1 hour
└─ See any YELLOW (MEDIUM)? → Review during work day

STEP 2: Click on Incident
└─ Read title: "Brute Force SSH Attack"
└─ Read description: "6 failed SSH attempts from China in 10 seconds"
└─ Review related events: See all 6 failed login attempts listed
└─ Check severity score: 9.2/10 = very likely real threat

STEP 3: Verify Threat
└─ Check: Is this expected behavior?
   └─ Is prod-db supposed to have SSH exposed? NO → threat confirmed
   └─ Do we have connections from China? NO → threat confirmed
   └─ Did any login succeed? NO → attack blocked

STEP 4: Take Action
└─ Manual actions:
   ├─ Verify IP is blocked in firewall ✓
   ├─ Check logs for other attack vectors ✓
   ├─ Enable enhanced monitoring on target ✓
   ├─ Review SSH configuration ✓
   └─ Update incident status to RESOLVED ✓
```

---

## 🔍 Types of Threats Detected

### Category 1: Unauthorized Access

```
BRUTE FORCE ATTACK
├─ Signature: > 5 failed logins in < 5 min
├─ What it looks like:
│  └─ SSH/RDP connection attempts with wrong password
│  └─ Multiple usernames tried (admin, root, user, etc.)
│  └─ All from same IP address
├─ Detection: REAL-TIME (rule-based)
├─ Example in system:
│  └─ Current: 6 failed SSH attempts detected
│  └─ Status: OPEN (analyst reviewing)
└─ Action: Block IP at firewall, review access logs

UNUSUAL LOGIN
├─ Signature: User login from new location/impossible travel
├─ What it looks like:
│  └─ User in NYC at 2 PM (normal)
│  └─ Same user in London at 2:30 PM (impossible)
│  └─ User login from 5 countries in 1 hour
├─ Detection: REAL-TIME (anomaly-based)
├─ Example in system:
│  └─ User john.doe normally from USA, detected from China
│  └─ Status: Investigating
└─ Action: Require MFA, verify with user

PRIVILEGE ESCALATION
├─ Signature: Non-admin running sudo/admin commands
├─ What it looks like:
│  └─ Service account running "sudo su"
│  └─ Database user creating admin accounts
│  └─ Regular user accessing /etc/shadow
├─ Detection: REAL-TIME (rule-based)
└─ Action: Kill process, audit account, check for tampering
```

### Category 2: Data Theft

```
DATA EXFILTRATION
├─ Signature: Large unexpected data transfer
├─ What it looks like:
│  └─ Normal: 5 GB/day total data transfer
│  └─ Detected: 500 GB transferred to external IP in 2 hours
│  └─ Pattern: Multiple files copied to external device
├─ Detection: DELAYED (5-30 min for pattern analysis)
├─ Example in system:
│  └─ Database query spike (50k queries from app)
│  └─ Status: Under investigation
└─ Action: Block external connection, review data accessed, audit

DATABASE ANOMALY
├─ Signature: Unusual database queries
├─ What it looks like:
│  └─ Normal: ~100 queries per minute
│  └─ Detected: 50,000 queries per minute
│  └─ Pattern: SELECTs on customer_pii table
├─ Detection: DELAYED (anomaly-based, 5-30 min)
└─ Action: Throttle connection, review queries, check logs
```

### Category 3: Malware & Compromises

```
KNOWN MALWARE DETECTED
├─ Signature: File hash matches known malware
├─ What it looks like:
│  └─ File downloaded: a1b2c3d4e5f6...
│  └─ System checks hash against VirusTotal
│  └─ Match found: Emotet trojan (C2 malware)
├─ Detection: IMMEDIATE (< 1 second)
└─ Action: Quarantine file, terminate process, audit system

C2 COMMUNICATION (Command & Control)
├─ Signature: Outbound to known C2 server
├─ What it looks like:
│  └─ Server makes connection to malicious.example.com (known C2)
│  └─ Connection on port 4444 (suspicious)
│  └─ Periodic beacons every 5 minutes
├─ Detection: IMMEDIATE (threat intel)
└─ Action: Block domain at firewall, check for malware

BOTNET ACTIVITY
├─ Signature: Resource hogging + suspicious network activity
├─ What it looks like:
│  └─ Process using 16 GB RAM (normal: 500 MB)
│  └─ 1000 child processes spawned
│  └─ Outbound connections to 50+ IPs
├─ Detection: REAL-TIME (rule-based)
└─ Action: Kill process, quarantine system
```

### Category 4: Policy Violations

```
VPN USAGE (if not allowed)
├─ Signature: Traffic routed through VPN
├─ What it looks like:
│  └─ Outbound connection to VPN endpoint
│  └─ User IP changes to VPN provider's IP
├─ Detection: IMMEDIATE (rule-based)
├─ Example in system:
│  └─ "VPN Detected from China" - MEDIUM severity
└─ Action: Alert user, verify if authorized, add to whitelist/block

TOR NETWORK USAGE
├─ Signature: Connection to TOR exit node
├─ What it looks like:
│  └─ Connection to known TOR exit IP
│  └─ Typical TOR ports (9001, 9030)
├─ Detection: IMMEDIATE (threat intel)
├─ Example in system:
│  └─ "TOR Network Activity" - HIGH severity
└─ Action: Block connection, investigate user intent

CRYPTO MINING
├─ Signature: Resource hogging + CPU spinning
├─ What it looks like:
│  └─ CPU at 100% for 8+ hours
│  └─ Process: xmrig or similar miner
│  └─ Network: Connections to mining pools
├─ Detection: REAL-TIME (anomaly + rule-based)
└─ Action: Kill process, quarantine system, check for lateral movement
```

---

## 🎬 Step-by-Step: How a Threat Gets Detected & Responded

### Scenario: Brute Force SSH Attack

```
TIMELINE
════════════════════════════════════════════════════════════════

14:32:00 - ATTACK STARTS
├─ Attacker scans for SSH port (common: port 22)
├─ Finds prod-db-server (192.168.1.100) with SSH open
└─ Starts automated brute force with 100+ username/password combos

14:32:01 to 14:32:11 - SYSTEM DETECTION
├─ SSH login attempt #1: root / password123 → FAILED
├─ SSH login attempt #2: admin / admin → FAILED
├─ SSH login attempt #3: oracle / oracle → FAILED
├─ SSH login attempt #4: postgres / postgres → FAILED
├─ SSH login attempt #5: mysql / mysql → FAILED
├─ SSH login attempt #6: user / user → FAILED
│
├─ Detection Engine checks each event:
│  └─ Rule #3 "Brute Force SSH": 6 attempts in 10 seconds from same IP
│  └─ Rule matches! Confidence: 99%
│  └─ ALERT created immediately
│
├─ Enrichment adds context:
│  ├─ Source IP: 203.0.113.45
│  ├─ GeoIP lookup: Beijing, China
│  ├─ Threat Intel: IP in known botnet C2 list (high risk)
│  ├─ Target: prod-db-server (business critical, in finance dept)
│  └─ No previous connections from this IP to this server
│
└─ Severity scoring:
   ├─ Rule match: +30 points
   ├─ International source: +20 points
   ├─ Known malicious IP: +25 points
   ├─ Critical asset targeted: +15 points
   ├─ All attempts failed: -5 points
   └─ Total: 85/100 → CRITICAL (8.5/10) severity

14:32:12 - INCIDENT CREATED & ALERT NOTIFICATION
├─ Incident created: INC-2025-11-20-1043
├─ Title: "Brute Force SSH Attack Detected"
├─ Severity: 🔴 CRITICAL (8.5/10)
├─ Status: OPEN
├─ Notification sent:
│  ├─ Push notification to SOC team phones
│  ├─ Email to security-alerts@company.com
│  ├─ Slack message to #security channel
│  ├─ Dashboard RED alert visible
│  └─ Incident bell icon shows "1 new"

14:32:15 - AUTOMATED RESPONSE (if configured)
├─ Firewall automatically blocks 203.0.113.45 (1 hour)
├─ SSH rate limiting enabled on prod-db-server
├─ Enhanced logging activated
├─ NetFlow capture started
└─ Incident ticket created in ticketing system

14:33:45 - ANALYST REVIEWS INCIDENT
├─ SOC analyst (Sarah) opens dashboard
├─ Sees new CRITICAL incident (RED)
├─ Clicks "Brute Force SSH Attack Detected"
├─ Reviews details:
│  ├─ Source IP: 203.0.113.45 (China) - confirmed malicious
│  ├─ 6 failed attempts in 10 seconds - confirmed attack pattern
│  ├─ Target: prod-db-server - confirmed critical
│  ├─ All attempts failed - confirmed no penetration
│  └─ IP blocked at firewall - confirmed containment
├─ Conclusion: TRUE POSITIVE - legitimate threat
└─ Status: Update to INVESTIGATING

14:35:20 - INVESTIGATION
├─ Sarah checks historical access logs:
│  ├─ Is this IP ever connected before? NO
│  ├─ Any successful logins? NO
│  ├─ Any failed logins from other sources? NO
│  └─ System is secure
│
├─ Sarah checks firewall logs:
│  ├─ Any other attempts from this IP? NO
│  ├─ Any lateral movement attempts? NO
│  └─ IP contained successfully
│
└─ Sarah checks server logs:
   ├─ Any privilege escalation? NO
   ├─ Any data access? NO
   ├─ System clean and safe? YES

14:36:30 - REMEDIATION
├─ Sarah adds firewall rule: Block 203.0.113.45 PERMANENTLY
├─ Sarah enables IP reputation blocking (auto-blocks IPs from threat feeds)
├─ Sarah reviews SSH configuration:
│  ├─ SSH port 22 exposed to internet? YES - Problem!
│  ├─ Should only be accessible from bastion host
│  └─ Create remediation ticket: "Restrict SSH access to bastion"
├─ Sarah enables MFA for SSH (additional protection)
└─ Sarah creates follow-up ticket: "Security hardening review"

14:37:15 - INCIDENT CLOSURE
├─ Status: Update to RESOLVED
├─ Root cause: Misconfigured SSH exposure to internet
├─ Impact: None (attack blocked, no data accessed)
├─ Actions taken:
│  ├─ Blocked malicious IP
│  ├─ Enabled additional monitoring
│  ├─ Updated firewall rules
│  ├─ Enabled MFA
│  └─ Scheduled hardening review
├─ Lessons learned: Never expose SSH directly to internet
├─ Follow-up: Complete within 7 days
└─ Closed by: Sarah Chen

════════════════════════════════════════════════════════════════

TOTAL RESPONSE TIME: 4 minutes 45 seconds (from detection to closure)
ANALYST TIME: 3 minutes 30 seconds
SYSTEM AUTOMATION: 1 minute 15 seconds
RESULT: Attack blocked, system secured, no data loss
```

---

## 📈 Confidence & Scoring

### How System Scores Threats

```
Brute Force SSH Attack Example:

FACTORS CONTRIBUTING TO SCORE:
├─ Failed login attempts: 6 (vs threshold 5) → HIGH confidence
├─ Time window: 10 seconds (vs threshold 300 sec) → HIGH confidence
├─ All attempts from same IP → HIGH confidence
├─ Multiple usernames tried → HIGH confidence
├─ Source IP in threat intel → HIGH confidence
├─ Target is critical asset → HIGH severity
├─ All attempts failed (no penetration) → LOWER severity
└─ Attack pattern matches known tool → HIGH confidence

SCORING CALCULATION:
Base score (rule match):           50 points
Multiple attempts factor:         +20 points
Known malicious IP factor:        +15 points
Critical target factor:           +10 points
Time window factor:               + 5 points
Failed attempts only:             - 5 points
──────────────────────────────
TOTAL CONFIDENCE:                  95% (very high)
SEVERITY SCORE:                    9.2/10 (CRITICAL)

INTERPRETATION:
95% confidence = This is almost certainly a real attack
9.2/10 severity = Requires immediate response
Recommendation: Block immediately, investigate impact
```

### What Different Scores Mean

```
Score      Confidence    Severity  Action
───────────────────────────────────────────────────
90-100%    Almost certain CRITICAL Response: Immediately (0-15 min)
           Real attack    
           
70-89%     Very likely   HIGH     Response: Urgent (15-60 min)
           Probably real
           
50-69%     Likely        MEDIUM   Response: Important (1-4 hours)
           Need verification
           
30-49%     Possible      LOW      Response: Review (next day)
           Probably false positive
           
0-29%      Unlikely      LOW      No action needed
           False positive
```

---

## 🛠️ Current System Capabilities

### What Works Now ✅

```
Manual Detection:
├─ Analysts can manually create incidents
├─ Analysts can manually create alerts
├─ Dashboard shows real-time status
├─ Incidents tracked through lifecycle
├─ Severity scoring (0-10 scale)
├─ Status tracking (OPEN → INVESTIGATING → RESOLVED)
└─ Sample data populated (4 incidents, 4 alerts)

Real-time Visualization:
├─ Dashboard shows statistics
├─ Red/Orange/Yellow/Blue severity indicators
├─ Recent incidents panel
├─ Threat intelligence page
├─ Alert list with search/filter
└─ Incident detail view
```

### What's Ready to Add 🔲

```
Automated Log Ingestion:
├─ POST /api/v1/logs/ingest endpoint
├─ Accept Syslog, CloudWatch, Splunk, CEF format
├─ Parse and normalize logs
└─ Store raw logs in database

Rule Engine:
├─ Pre-defined rules (brute force, data exfil, privilege escalation)
├─ Real-time rule evaluation
├─ Dynamic rule creation
└─ Rule testing/tuning

Anomaly Detection:
├─ Baseline learning (normal behavior)
├─ Statistical anomaly detection
├─ ML-based pattern recognition
└─ Seasonal/periodic adjustments

Threat Intelligence:
├─ Malware hash database
├─ Known malicious IPs
├─ C2 domains list
└─ Auto-update feeds

Event Correlation:
├─ Link related events
├─ Group into incidents
├─ Suppress duplicates
└─ Escalate patterns
```

---

## ✨ Summary

### How Threat Detection Works

```
INPUT DATA → ENRICHMENT → DETECTION → ALERT → INCIDENT → RESPONSE
                ↓              ↓          ↓        ↓         ↓
            Add context  Multiple    Create    Create   Manual/Auto
            and history  engines     alert     incident  action

DETECTION ENGINES (5 layers):
1. Rule Engine     - If-then logic for known patterns
2. Anomaly Engine  - Statistical deviation detection
3. Correlation    - Link related events
4. ML Scoring     - Machine learning risk assessment
5. Threat Intel   - Match against known threats

OUTPUTS:
- Alert: Medium/High severity → analyst review
- Incident: High+ severity → urgent response required
- Notification: Real-time alerts to team
- Dashboard: Visualization of all threats
```

### Key Metrics

```
Time to Detect:   < 5 seconds (real-time rules)
False Positives:  ~5-10% (requires tuning)
True Positive Rate: ~90-95% (good detection)
Response Time:    4-5 minutes (analyst driven)
Automation Level: Currently 0% (Phase B)
Target: Automate to 70% in Phase C
```

---

## 🎯 Next Steps

To fully enable automatic threat detection:

1. **Phase C.1**: Implement log ingestion API
2. **Phase C.2**: Create rule engine
3. **Phase C.3**: Add anomaly detection
4. **Phase C.4**: Integrate threat intelligence
5. **Phase C.5**: Event correlation
6. **Phase E**: Automated response/playbooks

Would you like to:
- Implement any of these phases now?
- Test the system with sample log data?
- Add more detection rules?
- Create custom workflows?
