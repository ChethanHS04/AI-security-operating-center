# 🚀 PRODUCTION DEPLOYMENT & OPERATIONAL GUIDE

**Phase C Complete → Production Deployment**  
**Date**: November 21, 2025

---

## 📋 Step-by-Step Deployment

### Step 1: Deploy to Production Infrastructure

#### Option A: Docker Containerization (Recommended)

**Create Dockerfile for ML Models Service:**
```dockerfile
# Dockerfile.ml-service
FROM python:3.9-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    gcc \
    g++ \
    && rm -rf /var/lib/apt/lists/*

# Copy requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy ML models
COPY ai_models/ ./ai_models/

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD python -c "from ai_models.backend_integration import get_model_manager; m=get_model_manager(); exit(0 if m else 1)"

CMD ["python", "-m", "uvicorn", "ai_models.backend_integration:app", "--host", "0.0.0.0", "--port", "8000"]
```

**Docker Compose Integration:**
```yaml
# docker-compose.yml (add to existing)
services:
  ml-service:
    build:
      context: .
      dockerfile: Dockerfile.ml-service
    container_name: ai-soc-ml
    ports:
      - "8001:8000"
    environment:
      - PYTHONUNBUFFERED=1
      - LOG_LEVEL=INFO
    volumes:
      - ./models:/app/models  # Persistent model storage
      - ./logs:/app/logs      # Log persistence
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/api/v1/ml/status"]
      interval: 30s
      timeout: 10s
      retries: 3

  backend:
    depends_on:
      - ml-service
    environment:
      - ML_SERVICE_URL=http://ml-service:8000
```

**Deploy:**
```bash
# Build images
docker-compose build

# Start services
docker-compose up -d

# Verify health
docker-compose ps
docker logs ai-soc-ml
```

#### Option B: Kubernetes Deployment

**ml-deployment.yaml:**
```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: ai-soc-ml-models
spec:
  replicas: 3
  selector:
    matchLabels:
      app: ai-soc-ml
  template:
    metadata:
      labels:
        app: ai-soc-ml
    spec:
      containers:
      - name: ml-service
        image: ai-soc/ml-models:1.0
        ports:
        - containerPort: 8000
        env:
        - name: PYTHONUNBUFFERED
          value: "1"
        resources:
          requests:
            memory: "512Mi"
            cpu: "500m"
          limits:
            memory: "2Gi"
            cpu: "1000m"
        livenessProbe:
          httpGet:
            path: /api/v1/ml/status
            port: 8000
          initialDelaySeconds: 30
          periodSeconds: 10
        volumeMounts:
        - name: models
          mountPath: /app/models
      volumes:
      - name: models
        persistentVolumeClaim:
          claimName: ml-models-pvc
---
apiVersion: v1
kind: Service
metadata:
  name: ai-soc-ml-service
spec:
  selector:
    app: ai-soc-ml
  ports:
  - protocol: TCP
    port: 8000
    targetPort: 8000
  type: LoadBalancer
```

**Deploy:**
```bash
kubectl apply -f ml-deployment.yaml
kubectl get pods -l app=ai-soc-ml
kubectl logs -l app=ai-soc-ml -f
```

#### Option C: Linux Systemd Service

**Create /etc/systemd/system/ai-soc-ml.service:**
```ini
[Unit]
Description=AI-SOC ML Models Service
After=network.target

[Service]
Type=simple
User=ai-soc
WorkingDirectory=/opt/ai-soc
ExecStart=/usr/bin/python3 -m uvicorn ai_models.backend_integration:app --host 0.0.0.0 --port 8000
Restart=always
RestartSec=10
StandardOutput=journal
StandardError=journal

[Install]
WantedBy=multi-user.target
```

**Enable and start:**
```bash
sudo systemctl daemon-reload
sudo systemctl enable ai-soc-ml
sudo systemctl start ai-soc-ml
sudo systemctl status ai-soc-ml
```

---

### Step 2: Supply Production Logs for Model Retraining

#### Log Format Requirements

**Supported Formats:**
- Syslog (RFC 3164 / RFC 5424)
- CEF (Common Event Format)
- JSON
- Custom delimited formats

**Expected Fields (Minimum):**
```json
{
  "timestamp": "2025-11-21T14:30:45.123Z",
  "source_ip": "192.168.1.100",
  "destination_ip": "10.0.0.50",
  "user": "john.doe",
  "event_type": "login|network|data_access|privilege_change",
  "severity": "low|medium|high|critical",
  "action": "allow|deny|alert",
  "protocol": "ssh|http|ftp|sql",
  "bytes_transferred": 1024,
  "duration_seconds": 30,
  "status": "success|failure"
}
```

#### Data Collection Script

**collect_logs.py:**
```python
#!/usr/bin/env python3
"""
Production Log Collection for AI-SOC Model Retraining
Aggregates logs from multiple sources
"""

import json
import os
from datetime import datetime, timedelta
from pathlib import Path
import gzip

def collect_syslog_logs(syslog_path: str, days: int = 30) -> list:
    """Collect and parse syslog entries"""
    logs = []
    cutoff_date = datetime.now() - timedelta(days=days)
    
    try:
        with open(syslog_path, 'r') as f:
            for line in f:
                # Parse syslog format
                if 'Login' in line or 'ssh' in line.lower():
                    logs.append({
                        'timestamp': datetime.now().isoformat(),
                        'event_type': 'login',
                        'raw': line.strip()
                    })
                elif 'network' in line.lower():
                    logs.append({
                        'timestamp': datetime.now().isoformat(),
                        'event_type': 'network',
                        'raw': line.strip()
                    })
    except FileNotFoundError:
        print(f"⚠️  Syslog not found at {syslog_path}")
    
    return logs

def collect_json_logs(log_dir: str, days: int = 30) -> list:
    """Collect JSON format logs"""
    logs = []
    cutoff_date = datetime.now() - timedelta(days=days)
    
    log_path = Path(log_dir)
    for log_file in log_path.glob('*.json*'):
        try:
            opener = gzip.open if log_file.suffix == '.gz' else open
            with opener(log_file, 'rt') as f:
                for line in f:
                    try:
                        entry = json.loads(line)
                        # Add timestamp if missing
                        if 'timestamp' not in entry:
                            entry['timestamp'] = datetime.now().isoformat()
                        logs.append(entry)
                    except json.JSONDecodeError:
                        continue
        except Exception as e:
            print(f"⚠️  Error reading {log_file}: {e}")
    
    return logs

def export_training_dataset(logs: list, output_path: str):
    """Export logs as training dataset"""
    with open(output_path, 'w') as f:
        for log in logs:
            f.write(json.dumps(log) + '\n')
    
    print(f"✅ Exported {len(logs)} logs to {output_path}")
    print(f"   Dataset ready for model retraining")

# Usage
if __name__ == '__main__':
    print("[*] Collecting production logs...")
    
    # Collect from multiple sources
    logs = []
    logs.extend(collect_syslog_logs('/var/log/syslog', days=30))
    logs.extend(collect_json_logs('/var/log/security-events', days=30))
    
    print(f"[*] Collected {len(logs)} log entries")
    
    # Export for training
    export_training_dataset(logs, 'production_logs.jsonl')
    
    print("[✓] Production logs collected and exported")
```

#### Run Data Collection

```bash
# Collect logs from your environment
python collect_logs.py

# Verify collected data
wc -l production_logs.jsonl
head -5 production_logs.jsonl
```

---

### Step 3: Tune Thresholds for Your Environment

#### Identify Current Thresholds

```python
# ai_models/config.py (Create this file)
"""
Configuration and threshold management
"""

class DetectionThresholds:
    """Anomaly detection thresholds"""
    
    # Anomaly Detection
    STATISTICAL_Z_SCORE_THRESHOLD = 3.0        # Standard deviations
    STATISTICAL_IQR_MULTIPLIER = 1.5           # IQR range
    ISOLATION_FOREST_CONTAMINATION = 0.05      # Expected anomaly rate
    TIME_SERIES_SENSITIVITY = 2.0              # EWMA sensitivity
    ENSEMBLE_CONFIDENCE_THRESHOLD = 0.85       # Ensemble voting threshold
    
    # Threat Scoring
    THREAT_SCORE_CRITICAL_THRESHOLD = 80       # Score >= 80 = CRITICAL
    THREAT_SCORE_HIGH_THRESHOLD = 60
    THREAT_SCORE_MEDIUM_THRESHOLD = 40
    THREAT_SCORE_LOW_THRESHOLD = 20
    
    # UBA
    UBA_RISK_CRITICAL_THRESHOLD = 85           # Risk score >= 85
    UBA_RISK_HIGH_THRESHOLD = 65
    UBA_RISK_MEDIUM_THRESHOLD = 40
    INSIDER_THREAT_THRESHOLD = 75              # Insider threat score
    COMPROMISED_ACCOUNT_THRESHOLD = 80         # Compromised account score
    
    # Behavioral Baselines
    BASELINE_LEARNING_PERIOD_DAYS = 14         # Learn for 2 weeks
    BASELINE_MINIMUM_SAMPLES = 100             # Min entries to establish baseline
    BASELINE_DEVIATION_MULTIPLIER = 2.5        # How far to flag as anomaly

class AlertConfiguration:
    """Alert generation settings"""
    
    # Alert fatigue reduction
    DUPLICATE_ALERT_WINDOW_MINUTES = 60        # Don't repeat same alert
    ALERT_AGGREGATION_ENABLED = True           # Group similar alerts
    ALERT_SEVERITY_MINIMUM = "medium"          # Only alert on medium+
    
    # Rate limiting
    MAX_ALERTS_PER_MINUTE = 100                # Prevent flooding
    MAX_ALERTS_PER_HOUR = 1000
    
    # Escalation
    AUTO_ESCALATE_ON_CRITICAL = True
    ESCALATION_THRESHOLD_MINUTES = 5           # Time to escalate

class ModelRetrainConfig:
    """Model retraining settings"""
    
    RETRAIN_INTERVAL_DAYS = 7                  # Retrain weekly
    RETRAIN_MINIMUM_NEW_SAMPLES = 10000        # Need X new samples
    TEST_SIZE_RATIO = 0.2                      # 20% for testing
    VALIDATION_SIZE_RATIO = 0.1                # 10% for validation
    CROSS_VALIDATION_FOLDS = 5
    
    # Drift detection
    DETECT_MODEL_DRIFT = True
    DRIFT_DETECTION_INTERVAL_HOURS = 24
    ACCURACY_DRIFT_THRESHOLD = 0.05            # Alert if accuracy drops >5%
```

#### Tuning Strategy

**Step 1: Baseline Collection (First Week)**
```python
# baseline_collection.py
"""
Collect baseline metrics for your environment
"""

import json
from datetime import datetime, timedelta
from ai_models.backend_integration import get_model_manager

def collect_baseline_metrics(log_file: str, duration_days: int = 7):
    """
    Run models on historical data to collect baseline metrics
    """
    manager = get_model_manager()
    metrics = {
        'anomalies_detected': 0,
        'threats_scored': [],
        'behaviors_analyzed': [],
        'collection_period': f"{duration_days} days",
        'timestamp': datetime.now().isoformat()
    }
    
    # Process historical logs
    with open(log_file, 'r') as f:
        for line in f:
            entry = json.loads(line)
            
            # Run through models
            if 'network_data' in entry:
                anomaly = manager.detect_anomaly(entry['network_data'])
                if anomaly.is_anomaly:
                    metrics['anomalies_detected'] += 1
            
            if 'threat_indicators' in entry:
                threat = manager.score_threat(entry['threat_indicators'])
                metrics['threats_scored'].append({
                    'score': threat.overall_score,
                    'severity': threat.severity
                })
            
            if 'user_activity' in entry:
                behavior = manager.analyze_user_behavior(
                    entry['user_id'],
                    entry['user_activity']
                )
                metrics['behaviors_analyzed'].append({
                    'score': behavior.risk_score,
                    'category': behavior.behavior_category
                })
    
    # Save baseline
    with open('baseline_metrics.json', 'w') as f:
        json.dump(metrics, f, indent=2)
    
    print(f"✅ Baseline collected:")
    print(f"   Anomalies: {metrics['anomalies_detected']}")
    print(f"   Threats scored: {len(metrics['threats_scored'])}")
    print(f"   Behaviors analyzed: {len(metrics['behaviors_analyzed'])}")
    
    return metrics

# Run baseline collection
if __name__ == '__main__':
    collect_baseline_metrics('production_logs.jsonl', duration_days=7)
```

**Step 2: Threshold Adjustment**
```python
# adjust_thresholds.py
"""
Adjust thresholds based on baseline metrics
"""

import json
from ai_models.config import DetectionThresholds

def analyze_baseline_and_recommend_thresholds(baseline_file: str):
    """
    Analyze baseline and recommend threshold adjustments
    """
    with open(baseline_file, 'r') as f:
        baseline = json.load(f)
    
    print("📊 THRESHOLD TUNING RECOMMENDATIONS\n")
    
    # Analyze anomaly detection
    anomaly_rate = baseline['anomalies_detected'] / 1000  # Normalize
    print("Anomaly Detection:")
    print(f"  Current anomaly rate: {anomaly_rate:.2%}")
    if anomaly_rate > 0.10:
        print(f"  ⚠️  High anomaly rate - Consider increasing Z-SCORE threshold")
        print(f"      Current: {DetectionThresholds.STATISTICAL_Z_SCORE_THRESHOLD}")
        print(f"      Suggested: {DetectionThresholds.STATISTICAL_Z_SCORE_THRESHOLD + 0.5}")
    elif anomaly_rate < 0.02:
        print(f"  ✅ Anomaly rate acceptable")
    
    # Analyze threat scoring
    print("\nThreat Scoring:")
    threats = baseline['threats_scored']
    avg_score = sum(t['score'] for t in threats) / len(threats)
    critical_pct = len([t for t in threats if t['severity'] == 'CRITICAL']) / len(threats)
    print(f"  Average threat score: {avg_score:.1f}")
    print(f"  Critical rate: {critical_pct:.2%}")
    if critical_pct > 0.15:
        print(f"  ⚠️  High critical rate - Consider raising CRITICAL threshold")
        print(f"      Current: {DetectionThresholds.THREAT_SCORE_CRITICAL_THRESHOLD}")
        print(f"      Suggested: {DetectionThresholds.THREAT_SCORE_CRITICAL_THRESHOLD + 10}")
    
    # Analyze UBA
    print("\nUser Behavior Analytics:")
    behaviors = baseline['behaviors_analyzed']
    avg_behavior_score = sum(b['score'] for b in behaviors) / len(behaviors)
    print(f"  Average behavior score: {avg_behavior_score:.1f}")
    if avg_behavior_score > 60:
        print(f"  ⚠️  Baseline risk elevated - Investigate normal behavior")
    
    return {
        'anomaly_rate': anomaly_rate,
        'avg_threat_score': avg_score,
        'avg_behavior_score': avg_behavior_score
    }

if __name__ == '__main__':
    analysis = analyze_baseline_and_recommend_thresholds('baseline_metrics.json')
```

**Step 3: Update Configuration**
```bash
# Update ai_models/config.py with tuned thresholds
# Restart backend service
sudo systemctl restart ai-soc-ml

# Verify thresholds applied
curl http://localhost:8000/api/v1/ml/status
```

---

### Step 4: Connect to SIEM/SOAR Playbooks

#### SIEM Integration (Splunk Example)

**Create Splunk Search Query:**
```spl
index=ai_soc_alerts severity=high OR severity=critical
| stats count by alert_type, severity
| table alert_type, severity, count
```

**Forward Alerts to Splunk:**
```python
# ai_models/integration/splunk_integration.py
"""
Send AI-SOC alerts to Splunk
"""

import requests
import json
from datetime import datetime

class SplunkIntegration:
    def __init__(self, splunk_hec_url: str, hec_token: str):
        self.url = splunk_hec_url
        self.token = hec_token
        self.headers = {
            'Authorization': f'Splunk {hec_token}',
            'Content-Type': 'application/json'
        }
    
    def send_alert(self, alert_data: dict):
        """Send alert to Splunk HEC"""
        payload = {
            'event': alert_data,
            'sourcetype': 'ai_soc_alert',
            'source': 'ai_models',
            'time': datetime.now().timestamp()
        }
        
        try:
            response = requests.post(
                f"{self.url}/services/collector",
                headers=self.headers,
                json=payload,
                verify=False
            )
            if response.status_code == 200:
                print("✅ Alert sent to Splunk")
            else:
                print(f"❌ Failed to send to Splunk: {response.text}")
        except Exception as e:
            print(f"❌ Error sending to Splunk: {e}")

# Usage
splunk = SplunkIntegration(
    'https://splunk.example.com:8088',
    'your-hec-token'
)

# Forward detection results
anomaly_result = manager.detect_anomaly(feature_vector)
splunk.send_alert({
    'detection_type': 'anomaly',
    'score': anomaly_result.score,
    'is_anomaly': anomaly_result.is_anomaly,
    'confidence': anomaly_result.confidence
})
```

#### SOAR Integration (Example: PagerDuty)

**Create Incident on Critical Alert:**
```python
# ai_models/integration/pagerduty_integration.py
"""
Create PagerDuty incidents for critical threats
"""

import requests
from datetime import datetime

class PagerDutyIntegration:
    def __init__(self, api_key: str, escalation_policy_id: str):
        self.api_key = api_key
        self.policy_id = escalation_policy_id
        self.headers = {
            'Authorization': f'Token token={api_key}',
            'Content-Type': 'application/json'
        }
    
    def create_incident(self, threat_data: dict):
        """Create PagerDuty incident for critical threat"""
        if threat_data['severity'] != 'CRITICAL':
            return None
        
        payload = {
            'incident': {
                'type': 'incident_reference',
                'title': f"[CRITICAL] {threat_data['threat_type']}",
                'service': {
                    'id': 'security-service-id',
                    'type': 'service_reference'
                },
                'urgency': 'high',
                'body': {
                    'type': 'incident_body',
                    'description': threat_data['recommendation']
                },
                'escalation_policy': {
                    'id': self.policy_id,
                    'type': 'escalation_policy_reference'
                }
            }
        }
        
        try:
            response = requests.post(
                'https://api.pagerduty.com/incidents',
                headers=self.headers,
                json=payload
            )
            if response.status_code == 201:
                incident = response.json()['incident']
                print(f"✅ Incident created: {incident['incident_number']}")
                return incident
        except Exception as e:
            print(f"❌ Error creating PagerDuty incident: {e}")
        
        return None

# Usage
pd = PagerDutyIntegration(
    'your-api-key',
    'escalation-policy-id'
)

threat_score = manager.score_threat(threat_data)
if threat_score.severity == 'CRITICAL':
    pd.create_incident({
        'threat_type': threat_score.attack_type,
        'severity': threat_score.severity,
        'recommendation': threat_score.recommendation
    })
```

---

### Step 5: Set Up Continuous Monitoring

#### Monitoring Script

**monitor_models.py:**
```python
#!/usr/bin/env python3
"""
Continuous monitoring of AI-SOC ML models
Tracks performance, detects drift, alerts on issues
"""

import time
import json
from datetime import datetime, timedelta
from collections import deque
import requests

class ModelMonitor:
    def __init__(self, check_interval_seconds: int = 60):
        self.interval = check_interval_seconds
        self.metrics_history = deque(maxlen=1440)  # 24 hours @ 1-min intervals
        self.ml_service_url = 'http://localhost:8000'
        self.alert_threshold = {
            'latency_ms': 150,  # Alert if >150ms
            'error_rate': 0.05,  # Alert if >5% errors
            'accuracy_drop': 0.10  # Alert if accuracy drops >10%
        }
    
    def check_model_health(self):
        """Check if models are responding"""
        try:
            response = requests.get(
                f'{self.ml_service_url}/api/v1/ml/status',
                timeout=5
            )
            if response.status_code == 200:
                return response.json(), True
            return None, False
        except Exception as e:
            print(f"❌ Health check failed: {e}")
            return None, False
    
    def measure_latency(self):
        """Measure inference latency"""
        start = time.time()
        try:
            requests.post(
                f'{self.ml_service_url}/api/v1/ml/detect-anomaly',
                json={'feature_vector': [1, 2, 3, 4, 5], 'threshold': 0.85},
                timeout=5
            )
            latency_ms = (time.time() - start) * 1000
            return latency_ms
        except Exception as e:
            print(f"❌ Latency measurement failed: {e}")
            return None
    
    def detect_performance_drift(self):
        """Detect model performance degradation"""
        if len(self.metrics_history) < 100:
            return None
        
        recent = list(self.metrics_history)[-60:]
        avg_latency = sum(m.get('latency_ms', 0) for m in recent) / len(recent)
        
        # Alert if latency increased significantly
        if avg_latency > self.alert_threshold['latency_ms']:
            return {
                'type': 'latency_degradation',
                'value': avg_latency,
                'threshold': self.alert_threshold['latency_ms']
            }
        
        return None
    
    def log_metrics(self, metrics: dict):
        """Log monitoring metrics"""
        timestamp = datetime.now().isoformat()
        log_entry = {
            'timestamp': timestamp,
            **metrics
        }
        
        self.metrics_history.append(log_entry)
        
        # Also write to file
        with open(f'monitoring_{datetime.now().strftime("%Y%m%d")}.jsonl', 'a') as f:
            f.write(json.dumps(log_entry) + '\n')
    
    def run(self):
        """Run continuous monitoring"""
        print("🔍 Starting Model Monitoring...")
        print(f"   Check interval: {self.interval}s")
        print(f"   Latency threshold: {self.alert_threshold['latency_ms']}ms")
        
        while True:
            try:
                # Check health
                status, is_healthy = self.check_model_health()
                
                # Measure latency
                latency = self.measure_latency()
                
                # Detect drift
                drift = self.detect_performance_drift()
                
                # Log metrics
                metrics = {
                    'is_healthy': is_healthy,
                    'latency_ms': latency,
                    'drift_detected': drift is not None
                }
                
                if status:
                    metrics.update(status)
                
                self.log_metrics(metrics)
                
                # Alert on issues
                if drift:
                    print(f"⚠️  ALERT: {drift['type']}")
                    print(f"   Current: {drift['value']:.1f}ms")
                    print(f"   Threshold: {drift['threshold']}ms")
                
                # Display status
                status_str = "✅ Healthy" if is_healthy else "❌ Unhealthy"
                print(f"[{datetime.now().strftime('%H:%M:%S')}] {status_str} | Latency: {latency:.1f}ms")
                
                time.sleep(self.interval)
                
            except KeyboardInterrupt:
                print("\n🛑 Monitoring stopped")
                break
            except Exception as e:
                print(f"❌ Monitoring error: {e}")
                time.sleep(self.interval)

if __name__ == '__main__':
    monitor = ModelMonitor(check_interval_seconds=60)
    monitor.run()
```

**Run Monitoring:**
```bash
# Terminal 1: Start monitoring
python monitor_models.py

# Terminal 2: View monitoring logs
tail -f monitoring_*.jsonl | jq .
```

#### Prometheus Metrics Export

**prometheus_exporter.py:**
```python
"""
Export AI-SOC metrics to Prometheus
"""

from prometheus_client import Counter, Histogram, Gauge, start_http_server
import time

# Metrics
detection_counter = Counter(
    'ai_soc_detections_total',
    'Total detections by type',
    ['detection_type', 'severity']
)

inference_latency = Histogram(
    'ai_soc_inference_latency_ms',
    'Inference latency in milliseconds',
    buckets=(10, 25, 50, 100, 250)
)

models_loaded = Gauge(
    'ai_soc_models_loaded',
    'Number of loaded models'
)

alert_queue = Gauge(
    'ai_soc_alert_queue_size',
    'Size of alert processing queue'
)

# Start Prometheus exporter
start_http_server(8002)  # Metrics on port 8002

print("✅ Prometheus exporter running on port 8002")
print("   Access metrics: http://localhost:8002/metrics")
```

**Prometheus Configuration (prometheus.yml):**
```yaml
global:
  scrape_interval: 15s
  evaluation_interval: 15s

scrape_configs:
  - job_name: 'ai-soc-ml'
    static_configs:
      - targets: ['localhost:8002']

  - job_name: 'ai-soc-backend'
    static_configs:
      - targets: ['localhost:8000']
```

---

## 📊 Deployment Checklist

- [ ] **Infrastructure**
  - [ ] Docker/K8s/Systemd deployed
  - [ ] Models accessible at endpoints
  - [ ] Health checks passing
  - [ ] Logging configured

- [ ] **Data Collection**
  - [ ] Production logs collected
  - [ ] Dataset exported (production_logs.jsonl)
  - [ ] Data quality validated
  - [ ] Privacy/compliance reviewed

- [ ] **Threshold Tuning**
  - [ ] Baseline metrics collected
  - [ ] Thresholds analyzed
  - [ ] Configuration updated
  - [ ] False positive rate acceptable

- [ ] **SIEM/SOAR Integration**
  - [ ] Splunk forwarder configured
  - [ ] PagerDuty integration tested
  - [ ] Incident creation working
  - [ ] Escalation policies configured

- [ ] **Monitoring**
  - [ ] Monitoring script running
  - [ ] Prometheus exporter active
  - [ ] Alerting configured
  - [ ] Dashboard created

---

## 🆘 Troubleshooting

### Models Not Responding
```bash
# Check service status
systemctl status ai-soc-ml
docker logs ai-soc-ml

# Check logs
tail -100 /var/log/ai-soc-ml.log

# Test endpoint
curl -X GET http://localhost:8000/api/v1/ml/status
```

### High Latency
```bash
# Check system resources
top -b -n1 | head -20
df -h
free -m

# Profile inference
python -m cProfile -s cumulative ai_models/testing/model_evaluation.py
```

### False Positive Storm
```bash
# Temporarily increase thresholds
# Edit ai_models/config.py
DetectionThresholds.STATISTICAL_Z_SCORE_THRESHOLD = 4.0

# Restart service
systemctl restart ai-soc-ml

# Analyze alerts
jq '.severity' alerts.jsonl | sort | uniq -c
```

---

## 📞 Support & Next Steps

**Deployment Complete?**
- ✅ Run verification: `python verify_phase_c.py`
- ✅ Check monitoring: `tail -f monitoring_*.jsonl`
- ✅ Review alerts: `jq . alerts.jsonl | head -20`

**Ready for Phase D?** Advanced automation and response workflows

---

*Last Updated: November 21, 2025*
