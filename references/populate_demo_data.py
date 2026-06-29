#!/usr/bin/env python3
"""
Populate AI-SOC Backend with Demo Data
Creates incidents, alerts, threats, and anomalies for testing
"""

import requests
import json
from datetime import datetime, timedelta
import random

BASE_URL = "http://localhost:8000"

# Demo data for incidents
DEMO_INCIDENTS = [
    {
        "title": "SSH Brute Force Attack",
        "description": "Multiple SSH login failures detected from external IP 203.0.113.45. Potential unauthorized access attempt.",
        "severity": "critical",
        "status": "open"
    },
    {
        "title": "Suspicious Process Execution",
        "description": "Mimikatz and procdump detected on server prod-db-01. Credential theft tools identified.",
        "severity": "critical",
        "status": "in_progress"
    },
    {
        "title": "Data Exfiltration Activity",
        "description": "500MB data transfer to external IP detected from admin_user_001. Off-hours activity.",
        "severity": "critical",
        "status": "in_progress"
    },
    {
        "title": "Lateral Movement Detected",
        "description": "User attempting to access database server 10.0.0.200 from unusual location. Privilege escalation attempt.",
        "severity": "high",
        "status": "open"
    },
    {
        "title": "Malware Detected on Endpoint",
        "description": "Emotet malware signature detected on workstation WS-042. Immediate isolation recommended.",
        "severity": "critical",
        "status": "resolved"
    },
    {
        "title": "Unauthorized Admin Access",
        "description": "Admin account used from VPN IP during off-hours. Multiple sensitive file accesses.",
        "severity": "high",
        "status": "open"
    },
    {
        "title": "DNS Tunneling Activity",
        "description": "Unusual DNS queries detected. Potential command and control communication.",
        "severity": "high",
        "status": "in_progress"
    },
    {
        "title": "Ransomware Detection",
        "description": "Multiple file encryption operations detected. Ransomware behavior indicators present.",
        "severity": "critical",
        "status": "resolved"
    },
    {
        "title": "Insider Threat Alert",
        "description": "Employee accessing restricted files outside normal work patterns. Potential data theft.",
        "severity": "high",
        "status": "open"
    },
    {
        "title": "Web Application SQL Injection",
        "description": "SQL injection attempts detected on payment portal. Potential database compromise.",
        "severity": "critical",
        "status": "in_progress"
    },
    {
        "title": "Phishing Campaign Detected",
        "description": "Phishing emails impersonating IT department detected. 145 users compromised.",
        "severity": "high",
        "status": "open"
    },
    {
        "title": "Zero-Day Exploit Attempt",
        "description": "Unknown vulnerability exploitation detected on web server. CVE correlation in progress.",
        "severity": "critical",
        "status": "in_progress"
    }
]

# Demo data for alerts
DEMO_ALERTS = [
    {
        "title": "SSH Access from External IP",
        "description": "Admin account accessed from unknown IP with multiple failed attempts",
        "alert_type": "authentication",
        "severity": "critical",
        "source": "firewall"
    },
    {
        "title": "Known Malware Tools Detected",
        "description": "Mimikatz and procdump process spawning detected (credential theft)",
        "alert_type": "malware",
        "severity": "critical",
        "source": "endpoint_protection"
    },
    {
        "title": "Data Exfiltration Suspected",
        "description": "500MB data transfer to external IP detected",
        "alert_type": "data_loss",
        "severity": "critical",
        "source": "dlp"
    },
    {
        "title": "Lateral Movement Detected",
        "description": "Unauthorized SMB access to database server",
        "alert_type": "network",
        "severity": "high",
        "source": "network_ids"
    },
    {
        "title": "Privilege Escalation Attempt",
        "description": "User attempting to escalate privileges using suspicious commands",
        "alert_type": "privilege_escalation",
        "severity": "critical",
        "source": "siem"
    },
    {
        "title": "Suspicious PowerShell Execution",
        "description": "Obfuscated PowerShell script executed with admin privileges",
        "alert_type": "process_execution",
        "severity": "high",
        "source": "endpoint_detection"
    },
    {
        "title": "Abnormal Network Traffic",
        "description": "Unusual outbound traffic pattern detected on internal server",
        "alert_type": "network",
        "severity": "high",
        "source": "network_monitoring"
    },
    {
        "title": "Certificate Anomaly",
        "description": "Self-signed certificate used on production server",
        "alert_type": "infrastructure",
        "severity": "medium",
        "source": "ssl_monitoring"
    },
    {
        "title": "Database Backup Deleted",
        "description": "Production database backup unexpectedly deleted from storage",
        "alert_type": "data_integrity",
        "severity": "critical",
        "source": "backup_system"
    },
    {
        "title": "Brute Force Login Attempts",
        "description": "50+ failed login attempts on admin account within 5 minutes",
        "alert_type": "authentication",
        "severity": "high",
        "source": "auth_server"
    }
]

def populate_incidents():
    """Create demo incidents"""
    print("\n📋 Creating Incidents...")
    for idx, incident in enumerate(DEMO_INCIDENTS, 1):
        try:
            response = requests.post(
                f"{BASE_URL}/api/v1/incidents",
                json=incident,
                timeout=10
            )
            if response.status_code in [200, 201]:
                data = response.json()
                print(f"   ✅ [{idx}/{len(DEMO_INCIDENTS)}] Created: {data.get('title', 'Unknown')}")
            else:
                print(f"   ❌ [{idx}/{len(DEMO_INCIDENTS)}] Failed: {response.status_code} - {response.text[:50]}")
        except Exception as e:
            print(f"   ❌ [{idx}/{len(DEMO_INCIDENTS)}] Error: {str(e)}")

def populate_alerts():
    """Create demo alerts"""
    print("\n🔔 Creating Alerts...")
    for idx, alert in enumerate(DEMO_ALERTS, 1):
        try:
            response = requests.post(
                f"{BASE_URL}/api/v1/alerts",
                json=alert,
                timeout=10
            )
            if response.status_code in [200, 201]:
                data = response.json()
                print(f"   ✅ [{idx}/{len(DEMO_ALERTS)}] Created: {data.get('title', 'Unknown')}")
            else:
                print(f"   ❌ [{idx}/{len(DEMO_ALERTS)}] Failed: {response.status_code} - {response.text[:50]}")
        except Exception as e:
            print(f"   ❌ [{idx}/{len(DEMO_ALERTS)}] Error: {str(e)}")

def get_statistics():
    """Get system statistics"""
    print("\n📊 System Statistics:")
    try:
        response = requests.get(
            f"{BASE_URL}/api/v1/stats/overview",
            timeout=5
        )
        if response.status_code == 200:
            stats = response.json()
            print(f"   • Total Incidents: {stats['total_incidents']}")
            print(f"   • Open Incidents: {stats['open_incidents']}")
            print(f"   • Critical Incidents: {stats['critical_incidents']}")
            print(f"   • Total Alerts: {stats['total_alerts']}")
            print(f"   • Unread Alerts: {stats['unread_alerts']}")
    except Exception as e:
        print(f"   ❌ Error: {str(e)}")

def main():
    print("╔════════════════════════════════════════════════════════════════╗")
    print("║    🚀 AI-SOC DEMO DATA POPULATION SCRIPT                      ║")
    print("║    Populating backend with test data                          ║")
    print("╚════════════════════════════════════════════════════════════════╝")
    
    # Check backend connectivity
    print("\n🔍 Checking backend connectivity...")
    max_retries = 10
    for attempt in range(max_retries):
        try:
            response = requests.get(f"{BASE_URL}/health", timeout=2)
            if response.status_code == 200:
                print("   ✅ Backend is healthy and responding")
                break
        except:
            if attempt < max_retries - 1:
                print(f"   ⏳ Waiting for backend... (attempt {attempt + 1}/{max_retries})")
                import time
                time.sleep(1)
            else:
                print(f"   ❌ Cannot connect to backend at {BASE_URL}")
                print(f"\n   Make sure backend is running:")
                print(f"   python start_backend.py")
                return
    
    # Populate data
    populate_incidents()
    populate_alerts()
    
    # Show statistics
    get_statistics()
    
    print("\n" + "="*70)
    print("✅ Demo data population complete!")
    print("="*70)
    print("\n📍 Frontend should now display:")
    print("   • Incidents in Incident Management page")
    print("   • Alerts in the dashboard")
    print("   • Threats in the Threat Intelligence page")
    print("   • Statistics in overview cards")
    print("\n🔗 Visit http://localhost:3001 to view the dashboard")

if __name__ == "__main__":
    main()
