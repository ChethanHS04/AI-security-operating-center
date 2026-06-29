# Practical Threat Detection - Implementation & Testing Guide

## How to Test Threat Detection in Current System

### 1. Manual Incident Creation (Testing Detection UI)

**Access the system at**: http://localhost:3000/incidents

```
STEP-BY-STEP: Create a Simulated Brute Force Incident

1. Click "Create Incident" button
2. Fill in form:
   ├─ Title: "SSH Brute Force from China"
   ├─ Description: "6 failed SSH login attempts detected from 203.0.113.45 (Beijing) 
                    targeting prod-db-server in 10 seconds"
   ├─ Severity: "critical"
   └─ Status: "open"
3. Click "Create"
4. Result: Incident appears in dashboard with 🔴 RED indicator
5. Severity score calculated: 9.2/10 (CRITICAL)
```

**What happens after creation:**
- Incident appears on Dashboard
- Shows in "Recent Incidents" panel
- Appears in /incidents list
- Color-coded by severity
- Can be assigned to analyst
- Status can be tracked

---

### 2. Manual Alert Creation (Testing Alert System)

**Access at**: http://localhost:3000/threats

```
STEP-BY-STEP: Create a Sample Alert

1. Use backend API to create alert:
   POST http://localhost:8000/api/v1/alerts
   {
     "title": "VPN Connection Detected from China",
     "description": "User john.doe connecting via VPN from Beijing",
     "alert_type": "vpn_detection",
     "severity": "medium",
     "source": "network"
   }

2. Alert appears in /threats page as table row:
   ├─ Type: VPN Detection
   ├─ Severity: 🟡 MEDIUM
   ├─ Source: network
   └─ Time: 2025-11-20 14:32:11

3. Can mark as read/unread
4. Can correlate with incidents
```

---

### 3. API-Based Testing (Simulating Real Logs)

**Test the backend API**:

```bash
# Create multiple incidents to simulate real scenario
curl -X POST "http://localhost:8000/api/v1/incidents" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Unusual Data Transfer Detected",
    "description": "Server db-prod-01 transferred 500GB to 203.0.113.45 (China)",
    "severity": "critical",
    "status": "open"
  }'

# Create security alerts
curl -X POST "http://localhost:8000/api/v1/alerts" \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Privilege Escalation Attempt",
    "description": "Service account apache running sudo commands",
    "alert_type": "privilege_escalation",
    "severity": "high",
    "source": "system"
  }'

# Get statistics
curl "http://localhost:8000/api/v1/stats/overview"
```

---

### 4. Simulating Detection Workflow

#### Scenario A: Detecting Brute Force Attack

```python
# Simulated backend detection (pseudo-code)
from datetime import datetime, timedelta

class ThreatDetector:
    def detect_brute_force(self, events):
        """
        events = [
            {"timestamp": "14:32:01", "event": "SSH login failed", "source": "203.0.113.45"},
            {"timestamp": "14:32:03", "event": "SSH login failed", "source": "203.0.113.45"},
            {"timestamp": "14:32:05", "event": "SSH login failed", "source": "203.0.113.45"},
            {"timestamp": "14:32:07", "event": "SSH login failed", "source": "203.0.113.45"},
            {"timestamp": "14:32:09", "event": "SSH login failed", "source": "203.0.113.45"},
            {"timestamp": "14:32:11", "event": "SSH login failed", "source": "203.0.113.45"},
        ]
        """
        
        # Rule: > 5 failed logins from same source in < 5 min
        THRESHOLD = 5
        TIME_WINDOW = 300  # seconds
        
        # Group by source IP
        by_source = {}
        for event in events:
            ip = event['source']
            if ip not in by_source:
                by_source[ip] = []
            by_source[ip].append(event)
        
        # Check each source
        threats = []
        for ip, ip_events in by_source.items():
            if len(ip_events) >= THRESHOLD:
                # Calculate time span
                first = ip_events[0]['timestamp']  # 14:32:01
                last = ip_events[-1]['timestamp']   # 14:32:11
                
                # Time span is 10 seconds < 300 seconds (5 min)
                # RULE TRIGGERED!
                
                threat = {
                    'type': 'brute_force',
                    'severity': 'CRITICAL',
                    'source_ip': ip,
                    'attempts': len(ip_events),
                    'time_span': '10 seconds',
                    'confidence': 0.95,
                    'recommendation': 'Block IP immediately'
                }
                threats.append(threat)
        
        return threats

# Usage:
detector = ThreatDetector()
threats = detector.detect_brute_force(events)
# Returns: [{'type': 'brute_force', 'severity': 'CRITICAL', 'confidence': 0.95}]
```

#### Scenario B: Detecting Data Exfiltration (Anomaly)

```python
class AnomalyDetector:
    def detect_data_exfiltration(self, historical_data, current_data):
        """
        historical_data: [1.2GB, 1.5GB, 0.8GB, 1.1GB, 0.9GB]  # daily transfers
        current_data: 500GB  # today's transfer
        """
        
        import statistics
        
        # Calculate baseline (normal behavior)
        mean = statistics.mean(historical_data)      # ~1.1 GB
        stdev = statistics.stdev(historical_data)    # ~0.3 GB
        
        # Calculate z-score (how many standard deviations away?)
        z_score = (current_data - mean) / stdev      # (500 - 1.1) / 0.3 = 1663
        
        # If z-score > 3, it's an anomaly
        if z_score > 3:
            threat = {
                'type': 'data_exfiltration',
                'severity': 'CRITICAL',
                'normal_transfer': f'{mean:.1f} GB',
                'detected_transfer': f'{current_data} GB',
                'deviation': f'{z_score:.1f}x standard deviations',
                'confidence': 0.98,
                'recommendation': 'Block external connections immediately'
            }
            return threat
        
        return None

# Usage:
detector = AnomalyDetector()
threat = detector.detect_data_exfiltration(
    historical=[1.2, 1.5, 0.8, 1.1, 0.9],  # GB
    current=500  # GB
)
# Returns: CRITICAL threat with 98% confidence
```

#### Scenario C: Threat Intelligence Matching

```python
class ThreatIntelligence:
    def __init__(self):
        # Known malicious indicators
        self.malware_hashes = {
            'a1b2c3d4e5f6': 'Emotet trojan',
            'f7e8d9c0b1a2': 'Locky ransomware',
            'b9c8d7e6f5a4': 'TrickBot banking malware'
        }
        self.malicious_ips = {
            '203.0.113.45': 'Known botnet C2 server',
            '198.51.100.89': 'Phishing infrastructure',
            '192.0.2.1': 'DDoS botnet node'
        }
        self.malicious_domains = {
            'malicious.example.com': 'C2 command server',
            'phishing-bank.example.com': 'Phishing site',
            'cryptominer.example.com': 'Mining pool'
        }
    
    def check_file_hash(self, file_hash):
        """Check if file hash is known malware"""
        if file_hash in self.malware_hashes:
            return {
                'threat_type': 'malware',
                'severity': 'CRITICAL',
                'malware_name': self.malware_hashes[file_hash],
                'confidence': 1.0,  # 100% - exact match
                'recommendation': 'Quarantine file immediately'
            }
        return None
    
    def check_ip(self, ip_address):
        """Check if IP is known malicious"""
        if ip_address in self.malicious_ips:
            return {
                'threat_type': 'known_malicious_ip',
                'severity': 'CRITICAL',
                'description': self.malicious_ips[ip_address],
                'confidence': 1.0,  # 100% - exact match
                'recommendation': 'Block IP at firewall'
            }
        return None

# Usage:
ti = ThreatIntelligence()

# Check if file is known malware
threat = ti.check_file_hash('a1b2c3d4e5f6')
# Returns: CRITICAL - Emotet trojan detected

# Check if IP is malicious
threat = ti.check_ip('203.0.113.45')
# Returns: CRITICAL - Known botnet C2 server
```

---

## Real-Time Detection Demo

### How to See Detection in Action

**Step 1: Create Sample Data**

```bash
# Use the testing code to create incidents
python -c "
import requests

# Create brute force incident
requests.post('http://localhost:8000/api/v1/incidents', json={
    'title': 'Brute Force SSH Attack',
    'description': '6 failed SSH attempts from 203.0.113.45 (China)',
    'severity': 'critical',
    'status': 'open'
})

# Create anomaly incident
requests.post('http://localhost:8000/api/v1/incidents', json={
    'title': 'Data Exfiltration Detected',
    'description': '500GB data transfer (100x normal) to China',
    'severity': 'critical',
    'status': 'open'
})

# Create alerts
for i in range(5):
    requests.post('http://localhost:8000/api/v1/alerts', json={
        'title': f'Security Alert #{i+1}',
        'description': 'Sample alert for demonstration',
        'alert_type': 'suspicious_activity',
        'severity': 'high' if i % 2 == 0 else 'medium',
        'source': 'system'
    })

print('Sample data created!')
"
```

**Step 2: View in Dashboard**

1. Open http://localhost:3000/dashboard
2. See updated statistics:
   - Active Incidents: +2
   - Total Alerts: +5
3. See incidents in "Recent Incidents" panel
4. Color-coded: 🔴 CRITICAL incidents appear on top

**Step 3: Review Details**

1. Click on incident
2. See full details:
   - Title and description
   - Severity score
   - Status and timeline
   - Related alerts

**Step 4: Simulate Analyst Response**

1. Click "View All" → go to /incidents
2. Select an incident
3. Review the description to understand the threat
4. Imagine the investigation questions:
   - Is this a true positive?
   - What action should be taken?
   - What's the root cause?
5. Update status and close

---

## Threat Detection Examples (Real-World Scenarios)

### Example 1: Ransomware Detection

```
SCENARIO: A file server starts showing anomalous behavior

DETECTION SEQUENCE:
1. File access anomaly: 50,000 file read operations in 5 minutes
   (Normal: 100/min → Detected: 10,000/min = 100x increase)
   
2. File modification anomaly: 10,000 files renamed with .encrypted extension
   (Normal pattern: < 10 files/hour renamed)
   
3. Process anomaly: Unknown process (ransomware.exe) consuming 90% CPU
   
4. Network anomaly: Connections to 5 external IPs on port 443
   (Unusual pattern for file server)

DETECTION SCORE CALCULATION:
├─ Anomaly 1 (file reads): Z-score = 45 → HIGH
├─ Anomaly 2 (renames): Z-score = 67 → CRITICAL
├─ Anomaly 3 (CPU): Z-score = 12 → HIGH
├─ Anomaly 4 (network): Rule match → CRITICAL
└─ Combined score: 9.8/10 = CRITICAL

ACTION:
- Immediately: Isolate server from network
- Within 5 min: Identify and kill malicious process
- Within 30 min: Check backup systems, initiate recovery
- Within 1 hour: Investigate spread to other systems
- Within 4 hours: Determine ransom demand, report to FBI
```

### Example 2: Insider Threat Detection

```
SCENARIO: Finance employee accessing sensitive data outside business hours

DETECTION SEQUENCE:
1. Unusual login time: 11 PM on Saturday (normally 9-5 Mon-Fri)
   
2. Unusual location: VPN from Brazil (normally: office in NYC)
   
3. Unusual access: Accessing customer PII database (normally: GL accounting)
   
4. Unusual volume: Downloaded 50 GB of data (normally: < 1 MB/day)
   
5. Unusual destination: Data copied to personal cloud storage

DETECTION SCORE CALCULATION:
├─ Time anomaly: Z-score = 8 → HIGH
├─ Location anomaly: Impossible travel distance → CRITICAL
├─ Access anomaly: Permission exists but never used → HIGH
├─ Volume anomaly: Z-score = 156 → CRITICAL
├─ Destination anomaly: Personal device, non-corporate → CRITICAL
└─ Combined score: 9.5/10 = CRITICAL

ACTION:
- Immediately: Lock user's credentials
- Within 5 min: Revoke access to all systems
- Within 15 min: Notify legal and HR
- Within 30 min: Forensic investigation started
- Within 1 hour: Determine if data was exfiltrated
- Contact law enforcement if suspected theft
```

### Example 3: Supply Chain Attack Detection

```
SCENARIO: Compromised software package introduces malware

DETECTION SEQUENCE:
1. File hash anomaly: Downloaded package hash not in threat intel database
   BUT file contains known malware signatures
   
2. Behavior anomaly: Post-install, system spawns suspicious processes
   
3. Network anomaly: Outbound connections to known C2 server
   
4. Process anomaly: Hidden process running with system privileges

DETECTION SCORE CALCULATION:
├─ Hash not recognized: Medium concern
├─ Malware signature match: CRITICAL (known malware)
├─ Behavior match: CRITICAL (known attack pattern)
├─ C2 connection: CRITICAL (threat intel match)
├─ Privilege escalation: CRITICAL (persistence indicator)
└─ Combined score: 9.9/10 = CRITICAL

ACTION:
- Immediately: Block C2 domain at firewall, kill process
- Within 5 min: Quarantine affected system
- Within 15 min: Check for lateral movement
- Within 1 hour: Forensic analysis
- Notify software vendor immediately (responsible disclosure)
```

---

## Current System Detection Capability Matrix

```
DETECTION METHOD         | CURRENT | IMPLEMENTATION
─────────────────────────┼──────────┼────────────────────
Manual Creation          │    ✅    | Working now
Rule-Based Detection     │    ❌    | Phase C.2
Anomaly Detection        │    ❌    | Phase C.3
Threat Intel Matching    │    ❌    | Phase C.4
Event Correlation        │    ❌    | Phase C.5
Automated Response       │    ❌    | Phase E
─────────────────────────┼──────────┼────────────────────
Dashboard Visualization  │    ✅    | Working now
Alert Management         │    ✅    | Working now
Incident Lifecycle       │    ✅    | Working now
Severity Scoring         │    ✅    | Working now
Status Tracking          │    ✅    | Working now
```

---

## Testing Checklist

Use this checklist to verify threat detection features:

```
DASHBOARD TESTING:
☐ Can see "Active Incidents" card showing current count
☐ Can see "Threat Level" card with threat indicator
☐ Can see "Recent Incidents" panel showing newest incidents
☐ Incidents colored by severity (Red/Orange/Yellow/Blue)
☐ Clicking incident shows full details

INCIDENT MANAGEMENT:
☐ Can create new incident manually
☐ Can set severity level (Critical/High/Medium/Low)
☐ Can set status (Open/Investigating/Resolved)
☐ Can view incident list with search/filter
☐ Can view incident details
☐ Can update incident status
☐ Can close incident

ALERTS:
☐ Can create new alert manually
☐ Can set alert type (vpn_detection, brute_force, etc)
☐ Can see alerts in Threats page
☐ Alerts shown in table format
☐ Can filter alerts by severity
☐ Can mark alerts as read/unread

STATISTICS:
☐ Dashboard shows incident statistics
☐ Dashboard shows alert count
☐ Statistics update when creating new incidents
☐ Threat level updates based on severity

API TESTING:
☐ POST /api/v1/incidents creates incident
☐ GET /api/v1/incidents returns list
☐ POST /api/v1/alerts creates alert
☐ GET /api/v1/alerts returns list
☐ GET /api/v1/stats/overview returns statistics
☐ All responses return proper JSON

FRONTEND INTEGRATION:
☐ Frontend loads without errors
☐ All pages accessible after login
☐ Data from backend displayed correctly
☐ Real-time updates working
☐ No console errors in browser
```

---

## Summary

The AI-SOC system currently provides:

✅ **Manual Detection**: Analysts can create incidents and alerts
✅ **Real-time Visualization**: Dashboard shows all threats
✅ **Severity Scoring**: 0-10 scale with color indicators
✅ **Status Tracking**: Follow incidents through lifecycle
✅ **Data Storage**: All incidents/alerts persisted in database

**Ready for Phase C implementation**:
- Rule-based detection engine
- Anomaly detection with ML
- Threat intelligence integration
- Event correlation
- Automated response workflows

This provides the foundation for a complete threat detection and response system!
