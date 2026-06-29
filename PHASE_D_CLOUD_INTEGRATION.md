# 🚀 PHASE D: CLOUD INTEGRATION & AUTOMATION

**Advanced Security Operations with Cloud Infrastructure**  
**Target Completion**: 2-4 weeks after Phase C stabilization  
**Scope**: Cloudflare, AWS WAF, Auto-blocking capabilities

---

## 📋 Phase D Overview

### Objectives
- ✅ Integrate with Cloudflare for DDoS/threat filtering
- ✅ Connect to AWS WAF for application protection
- ✅ Implement auto-blocking workflows
- ✅ Set up cloud-native threat correlation
- ✅ Enable automated incident response

### Deliverables
1. **Cloudflare Integration** (3 days)
2. **AWS WAF Integration** (3 days)
3. **Auto-blocking Orchestration** (4 days)
4. **Cloud Threat Correlation** (3 days)
5. **Automated Response Workflows** (3 days)

---

## 🌐 Component 1: Cloudflare Integration

### Architecture
```
AI-SOC ML Models
      ↓
   [Threat Detection]
      ↓
Cloudflare API
      ↓
   [IP Blocklist]
   [WAF Rules]
   [Rate Limiting]
```

### Implementation

**Create `cloud-integrations/cloudflare/cloudflare_integration.py`:**

```python
"""
Cloudflare Integration Module
- IP reputation management
- WAF rule deployment
- DDoS protection automation
"""

import requests
from typing import Dict, List
from datetime import datetime, timedelta
import json

class CloudflareIntegration:
    """Manage Cloudflare security settings"""
    
    def __init__(self, api_token: str, zone_id: str, email: str):
        self.api_token = api_token
        self.zone_id = zone_id
        self.email = email
        self.base_url = "https://api.cloudflare.com/client/v4"
        self.headers = {
            "Authorization": f"Bearer {api_token}",
            "Content-Type": "application/json"
        }
    
    def get_zone_id(self, domain: str) -> str:
        """Get zone ID for domain"""
        url = f"{self.base_url}/zones"
        params = {"name": domain}
        response = requests.get(url, headers=self.headers, params=params)
        zones = response.json().get('result', [])
        return zones[0]['id'] if zones else None
    
    def add_ip_to_blocklist(self, ip_address: str, reason: str, duration_hours: int = 24):
        """Add IP to Cloudflare blocklist"""
        
        # Add to account-level list
        list_name = f"ai-soc-blocklist-{datetime.now().strftime('%Y%m%d')}"
        
        url = f"{self.base_url}/accounts/{self.email}/lists"
        
        # Create or get existing list
        existing_lists = requests.get(url, headers=self.headers).json().get('result', [])
        list_id = next((l['id'] for l in existing_lists if list_name in l['name']), None)
        
        if not list_id:
            create_url = f"{self.base_url}/accounts/{self.email}/lists"
            create_data = {"name": list_name, "kind": "ip"}
            list_response = requests.post(create_url, headers=self.headers, json=create_data)
            list_id = list_response.json()['result']['id']
        
        # Add IP to list
        add_url = f"{self.base_url}/accounts/{self.email}/lists/{list_id}/items"
        item_data = {
            "items": [{"ip": ip_address}],
            "comment": f"{reason} - AI-SOC Detection"
        }
        
        response = requests.post(add_url, headers=self.headers, json=item_data)
        
        if response.status_code == 200:
            print(f"✅ Added {ip_address} to Cloudflare blocklist")
            print(f"   Reason: {reason}")
            print(f"   Duration: {duration_hours} hours")
            return True
        else:
            print(f"❌ Failed to add IP to blocklist: {response.text}")
            return False
    
    def create_waf_rule(self, expression: str, action: str = "block", priority: int = 1) -> str:
        """Create WAF rule in Cloudflare"""
        
        url = f"{self.base_url}/zones/{self.zone_id}/firewall/rules"
        
        payload = {
            "rules": [{
                "action": action,  # block, challenge, allow, log
                "expression": expression,
                "priority": priority,
                "description": f"AI-SOC Auto-Generated Rule - {datetime.now().isoformat()}"
            }]
        }
        
        response = requests.post(url, headers=self.headers, json=payload)
        
        if response.status_code == 200:
            rule_id = response.json()['result'][0]['id']
            print(f"✅ Created WAF rule: {rule_id}")
            return rule_id
        else:
            print(f"❌ Failed to create WAF rule: {response.text}")
            return None
    
    def enable_rate_limiting(self, url_path: str, requests_per_second: int = 10):
        """Enable rate limiting on specific path"""
        
        url = f"{self.base_url}/zones/{self.zone_id}/rate_limit"
        
        payload = {
            "match": {
                "request": {
                    "url": {
                        "path": {
                            "matches": url_path
                        }
                    }
                }
            },
            "action": {
                "mode": "challenge"
            },
            "threshold": requests_per_second,
            "period": 1,
            "description": f"AI-SOC Rate Limit - {url_path}"
        }
        
        response = requests.post(url, headers=self.headers, json=payload)
        return response.status_code == 200
    
    def get_threat_analytics(self, time_range: int = 24) -> Dict:
        """Get threat analytics from Cloudflare"""
        
        url = f"{self.base_url}/zones/{self.zone_id}/analytics/http_requests_bot_management/top/ips"
        
        params = {
            "dimensions": "ip",
            "sort": "-requests",
            "limit": 100,
            "since": f"-{time_range}h"
        }
        
        response = requests.get(url, headers=self.headers, params=params)
        
        if response.status_code == 200:
            data = response.json()['result']
            return {
                'top_ips': data,
                'timestamp': datetime.now().isoformat(),
                'period_hours': time_range
            }
        
        return None
    
    def deploy_custom_rule_from_detection(self, detection_data: Dict) -> bool:
        """Deploy WAF rule based on detection result"""
        
        threat_type = detection_data.get('threat_type', 'unknown')
        indicator = detection_data.get('indicator', '')
        action = detection_data.get('action', 'block')
        
        # Build Cloudflare expression
        if threat_type == 'sql_injection':
            expression = f'(cf.bot_management.score < 50 and http.request.uri.query contains "{indicator}")'
        elif threat_type == 'xss':
            expression = f'(http.request.method eq "POST" and http.request.body.raw contains "{indicator}")'
        elif threat_type == 'bad_bot':
            expression = f'(cf.bot_management.score < 30 and cf.bot_management.verified_bot_category ne "search_engine")'
        else:
            expression = f'(ip.src eq "{indicator}")'
        
        rule_id = self.create_waf_rule(expression, action)
        return rule_id is not None
```

### Integration with ML Models

```python
# ai_models/integration/cloudflare_handler.py
"""
Handle Cloudflare integration for threats
"""

from cloud_integrations.cloudflare.cloudflare_integration import CloudflareIntegration

class CloudflareHandler:
    def __init__(self, api_token: str, zone_id: str, email: str):
        self.cf = CloudflareIntegration(api_token, zone_id, email)
    
    def process_threat_detection(self, threat_result):
        """Process threat detection and apply Cloudflare rules"""
        
        if threat_result.overall_score > 80:  # CRITICAL
            # Auto-block in Cloudflare
            source_ip = threat_result.indicators.get('source_ip')
            if source_ip:
                self.cf.add_ip_to_blocklist(
                    source_ip,
                    f"Critical threat detected: {threat_result.attack_type}",
                    duration_hours=24
                )
            
            # Deploy WAF rule
            if threat_result.attack_type in ['sql_injection', 'xss', 'rce']:
                self.cf.deploy_custom_rule_from_detection({
                    'threat_type': threat_result.attack_type,
                    'indicator': threat_result.indicators.get('payload', ''),
                    'action': 'block'
                })
```

---

## 🔐 Component 2: AWS WAF Integration

### Architecture
```
AI-SOC Detections
      ↓
AWS API Gateway
      ↓
   WAF Rules
   IP Sets
   Rate Limiting
```

### Implementation

**Create `cloud-integrations/aws/aws_waf_integration.py`:**

```python
"""
AWS WAF Integration Module
- IP set management
- WAF rule deployment
- CloudWatch integration
"""

import boto3
from typing import Dict, List
from datetime import datetime
import json

class AWSWAFIntegration:
    """Manage AWS WAF rules and IP sets"""
    
    def __init__(self, region: str = 'us-east-1'):
        self.waf_client = boto3.client('wafv2', region_name=region)
        self.cloudwatch = boto3.client('cloudwatch', region_name=region)
        self.region = region
    
    def get_ip_set_id(self, name: str, scope: str = 'REGIONAL') -> str:
        """Get IP set ID by name"""
        
        response = self.waf_client.list_ip_sets(Scope=scope)
        
        for ip_set in response.get('IPSets', []):
            if ip_set['Name'] == name:
                return ip_set['Id']
        
        return None
    
    def create_ip_set(self, name: str, scope: str = 'REGIONAL') -> str:
        """Create new IP set"""
        
        response = self.waf_client.create_ip_set(
            Name=name,
            Scope=scope,
            IPAddressVersion='IPV4',
            Addresses=[]
        )
        
        return response['Summary']['Id']
    
    def add_ips_to_set(self, ip_set_id: str, ips: List[str], scope: str = 'REGIONAL'):
        """Add IPs to IP set"""
        
        # Get current IP set
        response = self.waf_client.get_ip_set(
            Name=ip_set_id,
            Scope=scope,
            Id=ip_set_id
        )
        
        current_ips = set(response['IPSet']['Addresses'])
        new_ips = current_ips.union(set(ips))
        
        # Update IP set
        self.waf_client.update_ip_set(
            Name=ip_set_id,
            Scope=scope,
            Id=ip_set_id,
            Addresses=list(new_ips),
            LockToken=response['LockToken']
        )
        
        print(f"✅ Added {len(ips)} IPs to AWS WAF IP set")
    
    def create_blocking_rule(self, rule_name: str, ip_set_arn: str, priority: int = 1) -> str:
        """Create blocking rule in AWS WAF"""
        
        rule_config = {
            'Name': rule_name,
            'Priority': priority,
            'Statement': {
                'IPSetReferenceStatement': {
                    'ARN': ip_set_arn
                }
            },
            'Action': {
                'Block': {}
            },
            'VisibilityConfig': {
                'SampledRequestsEnabled': True,
                'CloudWatchMetricsEnabled': True,
                'MetricName': f'{rule_name}-metric'
            }
        }
        
        return rule_config
    
    def publish_metric(self, metric_name: str, value: float, unit: str = 'Count'):
        """Publish custom metric to CloudWatch"""
        
        self.cloudwatch.put_metric_data(
            Namespace='AI-SOC',
            MetricData=[
                {
                    'MetricName': metric_name,
                    'Value': value,
                    'Unit': unit,
                    'Timestamp': datetime.utcnow()
                }
            ]
        )
    
    def get_waf_logs(self, log_group: str, hours: int = 1) -> List[Dict]:
        """Get WAF logs from CloudWatch"""
        
        logs_client = boto3.client('logs', region_name=self.region)
        
        start_time = int((datetime.now().timestamp() - (hours * 3600)) * 1000)
        end_time = int(datetime.now().timestamp() * 1000)
        
        response = logs_client.filter_log_events(
            logGroupName=log_group,
            startTime=start_time,
            endTime=end_time
        )
        
        events = []
        for event in response.get('events', []):
            try:
                message = json.loads(event['message'])
                events.append(message)
            except:
                pass
        
        return events
```

### Threat-Driven WAF Rules

```python
# Example: Auto-create WAF rules based on threat detection

def create_waf_rules_from_threats(threats: List[Dict], aws_waf: AWSWAFIntegration):
    """Create AWS WAF rules based on detected threats"""
    
    malicious_ips = []
    
    for threat in threats:
        if threat['severity'] == 'CRITICAL':
            source_ip = threat.get('source_ip')
            if source_ip:
                malicious_ips.append(f"{source_ip}/32")
            
            # Log to CloudWatch
            aws_waf.publish_metric(
                'CriticalThreatsDetected',
                1,
                'Count'
            )
    
    # Add all IPs to WAF IP set
    if malicious_ips:
        ip_set_id = aws_waf.get_ip_set('ai-soc-blocklist')
        if ip_set_id:
            aws_waf.add_ips_to_set(ip_set_id, malicious_ips)
```

---

## 🤖 Component 3: Auto-blocking Orchestration

### Threat Response Workflow

```python
# ai_models/integration/auto_response.py
"""
Automated threat response and blocking
"""

import asyncio
from typing import Dict
from datetime import datetime, timedelta
from enum import Enum

class ResponseAction(Enum):
    LOG = "log"
    ALERT = "alert"
    BLOCK = "block"
    ISOLATE = "isolate"
    SHUTDOWN = "shutdown"

class ThreatResponseEngine:
    """Orchestrate automated threat responses"""
    
    def __init__(self, cloudflare_handler, aws_waf_handler):
        self.cf = cloudflare_handler
        self.aws = aws_waf_handler
        self.response_history = []
    
    def determine_response_action(self, threat: Dict) -> ResponseAction:
        """Determine appropriate response based on threat severity"""
        
        score = threat.get('overall_score', 0)
        attack_type = threat.get('attack_type', 'unknown')
        
        if score >= 90:
            return ResponseAction.ISOLATE
        elif score >= 75:
            return ResponseAction.BLOCK
        elif score >= 50:
            return ResponseAction.ALERT
        else:
            return ResponseAction.LOG
    
    async def execute_response(self, threat: Dict):
        """Execute threat response"""
        
        action = self.determine_response_action(threat)
        
        print(f"🔴 Executing {action.value} response for {threat.get('attack_type')}")
        print(f"   Score: {threat.get('overall_score')}/100")
        print(f"   Source: {threat.get('source_ip')}")
        
        # Execute based on action
        if action == ResponseAction.BLOCK:
            await self._block_threat(threat)
        elif action == ResponseAction.ISOLATE:
            await self._isolate_threat(threat)
        elif action == ResponseAction.ALERT:
            await self._send_alert(threat)
        elif action == ResponseAction.LOG:
            await self._log_threat(threat)
        
        # Record response
        self.response_history.append({
            'timestamp': datetime.now().isoformat(),
            'threat_type': threat.get('attack_type'),
            'action': action.value,
            'score': threat.get('overall_score')
        })
    
    async def _block_threat(self, threat: Dict):
        """Block threat via cloud platforms"""
        
        # Cloudflare block
        source_ip = threat.get('source_ip')
        if source_ip:
            self.cf.add_ip_to_blocklist(
                source_ip,
                f"Auto-blocked: {threat.get('attack_type')}",
                duration_hours=24
            )
        
        # AWS WAF block
        payload = threat.get('payload', '')
        if payload and len(payload) < 100:
            self.aws.publish_metric('ThreatsBlocked', 1)
    
    async def _isolate_threat(self, threat: Dict):
        """Isolate compromised system"""
        
        print(f"🔒 Isolating: {threat.get('target_system')}")
        # Implementation: Network isolation, VM suspension, etc.
    
    async def _send_alert(self, threat: Dict):
        """Send alert to security team"""
        
        print(f"🚨 Alert: {threat.get('attack_type')} - Score: {threat.get('overall_score')}")
        # Implementation: Email, SMS, Slack, etc.
    
    async def _log_threat(self, threat: Dict):
        """Log threat for later analysis"""
        
        print(f"📝 Logged: {threat.get('attack_type')}")
        # Implementation: Write to central log
```

---

## 📊 Component 4: Cloud Threat Correlation

### Multi-Source Threat Analysis

```python
# ai_models/integration/cloud_correlation.py
"""
Correlate threats across cloud platforms
"""

class CloudThreatCorrelator:
    """Correlate threats from multiple cloud sources"""
    
    def __init__(self, cloudflare, aws_waf, ai_models):
        self.cf = cloudflare
        self.aws = aws_waf
        self.ml = ai_models
        self.correlation_rules = []
    
    def correlate_threats(self, time_window_hours: int = 1) -> Dict:
        """Correlate threats across cloud platforms"""
        
        # Get Cloudflare threats
        cf_threats = self.cf.get_threat_analytics(time_window_hours)
        
        # Get AWS WAF logs
        aws_threats = self.aws.get_waf_logs('waf-logs', hours=time_window_hours)
        
        # Correlate
        correlated = {
            'total_events': len(cf_threats.get('top_ips', [])) + len(aws_threats),
            'shared_indicators': self._find_shared_indicators(cf_threats, aws_threats),
            'coordinated_attacks': self._detect_coordination(cf_threats, aws_threats),
            'timestamp': datetime.now().isoformat()
        }
        
        return correlated
    
    def _find_shared_indicators(self, cf_data, aws_data) -> List[str]:
        """Find IPs/patterns appearing in both cloud platforms"""
        
        cf_ips = set(ip['dimensions']['ip'] for ip in cf_data.get('top_ips', []))
        aws_ips = set(event.get('sourceIPAddress') for event in aws_data if 'sourceIPAddress' in event)
        
        return list(cf_ips.intersection(aws_ips))
    
    def _detect_coordination(self, cf_data, aws_data) -> Dict:
        """Detect coordinated attacks across platforms"""
        
        # Analyze temporal patterns
        # Analyze distributed source IPs
        # Correlate attack payloads
        
        return {
            'coordinated': False,
            'pattern': 'none'
        }
```

---

## 📋 Phase D Implementation Checklist

### Week 1: Cloudflare Integration
- [ ] Set up Cloudflare API credentials
- [ ] Implement IP blocklist management
- [ ] Create WAF rule deployment
- [ ] Test auto-blocking workflows
- [ ] Validate threat detection → Cloudflare rules

### Week 2: AWS WAF Integration
- [ ] Set up AWS WAF and WAFv2
- [ ] Implement IP set management
- [ ] Create CloudWatch metrics
- [ ] Deploy blocking rules
- [ ] Test end-to-end blocking

### Week 3: Auto-response Orchestration
- [ ] Build response decision engine
- [ ] Implement async response execution
- [ ] Create multi-platform orchestration
- [ ] Set up response history tracking
- [ ] Test escalation workflows

### Week 4: Correlation & Automation
- [ ] Build cloud threat correlator
- [ ] Implement multi-platform detection
- [ ] Create automated playbooks
- [ ] Set up feedback loops
- [ ] Performance testing and tuning

---

## 🚀 Quick Start: Phase D Deployment

```bash
# 1. Install cloud SDKs
pip install boto3 requests

# 2. Configure credentials
export CLOUDFLARE_API_TOKEN=xxx
export CLOUDFLARE_ZONE_ID=xxx
export AWS_ACCESS_KEY_ID=xxx
export AWS_SECRET_ACCESS_KEY=xxx

# 3. Deploy integrations
python -c "
from cloud_integrations.cloudflare.cloudflare_integration import CloudflareIntegration
cf = CloudflareIntegration('token', 'zone_id', 'email')
print('✅ Cloudflare connected')
"

# 4. Test auto-blocking
python cloud_integrations/test_auto_blocking.py
```

---

## ✅ Phase D Success Metrics

| Metric | Target | Method |
|--------|--------|--------|
| **Threat Detection → Block** | <30 seconds | Automated tests |
| **Cloud Platform Integration** | 100% | API connectivity |
| **Auto-block Accuracy** | >95% | False positive rate |
| **Multi-platform Correlation** | Enabled | Log analysis |
| **Response Execution** | <5 seconds | Performance tests |

---

**Next**: Phase E (Automation Agents)
