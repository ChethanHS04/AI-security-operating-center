import requests

BASE_URL = 'http://localhost:8000'

incidents = [
    {'title': 'SSH Brute Force Attack', 'description': 'Multiple SSH login failures detected from external IP', 'severity': 'critical', 'status': 'open'},
    {'title': 'Suspicious Process Execution', 'description': 'Mimikatz and procdump detected on server', 'severity': 'critical', 'status': 'in_progress'},
    {'title': 'Data Exfiltration Activity', 'description': '500MB data transfer to external IP detected', 'severity': 'critical', 'status': 'in_progress'},
    {'title': 'Lateral Movement Detected', 'description': 'User attempting to access database server', 'severity': 'high', 'status': 'open'},
    {'title': 'Malware Detected on Endpoint', 'description': 'Emotet malware signature detected', 'severity': 'critical', 'status': 'resolved'},
    {'title': 'Unauthorized Admin Access', 'description': 'Admin account used from VPN during off-hours', 'severity': 'high', 'status': 'open'},
    {'title': 'DNS Tunneling Activity', 'description': 'Unusual DNS queries detected', 'severity': 'high', 'status': 'in_progress'},
    {'title': 'Ransomware Detection', 'description': 'Multiple file encryption operations detected', 'severity': 'critical', 'status': 'resolved'},
    {'title': 'Insider Threat Alert', 'description': 'Employee accessing restricted files', 'severity': 'high', 'status': 'open'},
    {'title': 'Web Application SQL Injection', 'description': 'SQL injection attempts detected', 'severity': 'critical', 'status': 'in_progress'},
    {'title': 'Phishing Campaign Detected', 'description': 'Phishing emails impersonating IT', 'severity': 'high', 'status': 'open'},
    {'title': 'Zero-Day Exploit Attempt', 'description': 'Unknown vulnerability exploitation', 'severity': 'critical', 'status': 'in_progress'}
]

alerts = [
    {'title': 'SSH Access from External IP', 'description': 'Admin account accessed from unknown IP', 'alert_type': 'authentication', 'severity': 'critical', 'source': 'firewall'},
    {'title': 'Known Malware Tools Detected', 'description': 'Mimikatz detected on system', 'alert_type': 'malware', 'severity': 'critical', 'source': 'endpoint_protection'},
    {'title': 'Data Exfiltration Suspected', 'description': '500MB transfer to external IP', 'alert_type': 'data_loss', 'severity': 'critical', 'source': 'dlp'},
    {'title': 'Lateral Movement Detected', 'description': 'Unauthorized SMB access detected', 'alert_type': 'network', 'severity': 'high', 'source': 'network_ids'},
    {'title': 'Privilege Escalation Attempt', 'description': 'User escalating privileges', 'alert_type': 'privilege_escalation', 'severity': 'critical', 'source': 'siem'},
    {'title': 'Suspicious PowerShell Execution', 'description': 'Obfuscated PowerShell script executed', 'alert_type': 'process_execution', 'severity': 'high', 'source': 'endpoint_detection'},
    {'title': 'Abnormal Network Traffic', 'description': 'Unusual outbound traffic pattern', 'alert_type': 'network', 'severity': 'high', 'source': 'network_monitoring'},
    {'title': 'Certificate Anomaly', 'description': 'Self-signed certificate used', 'alert_type': 'infrastructure', 'severity': 'medium', 'source': 'ssl_monitoring'},
    {'title': 'Database Backup Deleted', 'description': 'Production database backup deleted', 'alert_type': 'data_integrity', 'severity': 'critical', 'source': 'backup_system'},
    {'title': 'Brute Force Login Attempts', 'description': '50+ failed login attempts', 'alert_type': 'authentication', 'severity': 'high', 'source': 'auth_server'}
]

print('\n📋 Creating 12 demo incidents...')
for i, inc in enumerate(incidents, 1):
    try:
        r = requests.post(f'{BASE_URL}/api/v1/incidents', json=inc, timeout=10)
        title = inc['title'][:35]
        print(f'   ✅ [{i}/12] {title}')
    except Exception as e:
        print(f'   ❌ [{i}/12] Error: {str(e)[:30]}')

print('\n🔔 Creating 10 demo alerts...')
for i, alert in enumerate(alerts, 1):
    try:
        r = requests.post(f'{BASE_URL}/api/v1/alerts', json=alert, timeout=10)
        title = alert['title'][:35]
        print(f'   ✅ [{i}/10] {title}')
    except Exception as e:
        print(f'   ❌ [{i}/10] Error: {str(e)[:30]}')

print('\n✅ Demo data population complete!')
print('\n📊 Verifying data...')
try:
    r = requests.get(f'{BASE_URL}/api/v1/stats/overview')
    stats = r.json()
    print(f'   • Total Incidents: {stats["total_incidents"]}')
    print(f'   • Total Alerts: {stats["total_alerts"]}')
    print(f'   • Open Incidents: {stats["open_incidents"]}')
    print(f'   • Critical Incidents: {stats["critical_incidents"]}')
except:
    pass

print('\n🔗 Refresh http://localhost:3001 to see updated dashboard')
