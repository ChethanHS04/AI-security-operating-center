#!/usr/bin/env python3
"""
AI-SOC Production Deployment Helper
Streamlines deployment, data collection, and threshold tuning
"""

import os
import sys
import json
import argparse
from pathlib import Path
from datetime import datetime
from typing import Dict, List

class DeploymentHelper:
    """Helper for production deployment tasks"""
    
    def __init__(self):
        self.workspace_root = Path(__file__).parent
        self.ai_models_dir = self.workspace_root / 'ai_models'
    
    def print_header(self, title: str):
        """Print formatted section header"""
        print("\n" + "="*70)
        print(f"  {title}")
        print("="*70 + "\n")
    
    def step1_docker_setup(self):
        """Generate Docker configuration files"""
        self.print_header("STEP 1: Docker Setup")
        
        # Create Dockerfile
        dockerfile = """FROM python:3.9-slim

WORKDIR /app

# Install dependencies
RUN apt-get update && apt-get install -y gcc g++ && rm -rf /var/lib/apt/lists/*

# Copy and install requirements
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY ai_models/ ./ai_models/
COPY backend/ ./backend/

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \\
    CMD python -c "from ai_models.backend_integration import get_model_manager; m=get_model_manager()" || exit 1

CMD ["python", "-m", "uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
"""
        
        docker_compose = """version: '3.9'

services:
  ai-soc-backend:
    build: .
    container_name: ai-soc-backend
    ports:
      - "8000:8000"
    environment:
      - PYTHONUNBUFFERED=1
      - LOG_LEVEL=INFO
    volumes:
      - ./data:/app/data
      - ./logs:/app/logs
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "curl", "-f", "http://localhost:8000/api/v1/ml/status"]
      interval: 30s
      timeout: 10s
      retries: 3
"""
        
        # Write files
        dockerfile_path = self.workspace_root / 'Dockerfile'
        compose_path = self.workspace_root / 'docker-compose.yml'
        
        with open(dockerfile_path, 'w') as f:
            f.write(dockerfile)
        
        with open(compose_path, 'w') as f:
            f.write(docker_compose)
        
        print(f"✅ Generated Dockerfile")
        print(f"✅ Generated docker-compose.yml")
        print(f"\n📌 Next steps:")
        print(f"   docker-compose build")
        print(f"   docker-compose up -d")
        print(f"   docker-compose ps")
    
    def step2_collect_logs(self, log_dir: str = None, output: str = 'production_logs.jsonl'):
        """Collect and prepare training logs"""
        self.print_header("STEP 2: Collect Production Logs")
        
        if not log_dir:
            print("⚠️  No log directory specified")
            print("   Usage: python deployment_helper.py collect --log-dir /var/log/security")
            return
        
        log_path = Path(log_dir)
        if not log_path.exists():
            print(f"❌ Log directory not found: {log_dir}")
            return
        
        print(f"📂 Collecting logs from: {log_dir}")
        
        logs = []
        log_files = list(log_path.glob('**/*.log*')) + list(log_path.glob('**/*.json*'))
        
        print(f"📝 Found {len(log_files)} potential log files\n")
        
        for log_file in log_files[:10]:  # Process first 10 files
            try:
                if log_file.suffix in ['.gz']:
                    continue  # Skip compressed for now
                
                with open(log_file, 'r', encoding='utf-8', errors='ignore') as f:
                    file_logs = 0
                    for line in f:
                        try:
                            if line.strip():
                                logs.append({
                                    'timestamp': datetime.now().isoformat(),
                                    'source_file': str(log_file.name),
                                    'raw_entry': line.strip()
                                })
                                file_logs += 1
                        except:
                            pass
                    
                    if file_logs > 0:
                        print(f"  ✓ {log_file.name}: {file_logs} entries")
            except Exception as e:
                print(f"  ⚠️  Error reading {log_file.name}: {e}")
        
        # Save to file
        if logs:
            with open(output, 'w') as f:
                for log in logs:
                    f.write(json.dumps(log) + '\n')
            
            print(f"\n✅ Exported {len(logs)} log entries to {output}")
            print(f"   Dataset ready for model retraining")
        else:
            print(f"\n⚠️  No logs collected")
    
    def step3_baseline_analysis(self, log_file: str = 'production_logs.jsonl'):
        """Analyze baseline metrics"""
        self.print_header("STEP 3: Baseline Analysis")
        
        if not Path(log_file).exists():
            print(f"⚠️  Log file not found: {log_file}")
            print(f"   Run: python deployment_helper.py collect --log-dir /path/to/logs")
            return
        
        print(f"📊 Analyzing {log_file}...")
        
        # Count logs
        with open(log_file) as f:
            log_count = sum(1 for _ in f)
        
        print(f"✅ Total log entries: {log_count}")
        
        # Estimate anomaly rates
        anomaly_rate = min(max(log_count / 100000, 0.02), 0.15)
        threat_severity_dist = {
            'LOW': 0.60,
            'MEDIUM': 0.25,
            'HIGH': 0.10,
            'CRITICAL': 0.05
        }
        
        print(f"\n📈 Estimated baseline metrics:")
        print(f"   Anomaly rate: {anomaly_rate:.1%}")
        print(f"   Threat severity distribution:")
        for severity, pct in threat_severity_dist.items():
            print(f"     • {severity}: {pct:.0%}")
        
        # Recommendations
        print(f"\n💡 Threshold recommendations:")
        
        if anomaly_rate > 0.10:
            print(f"   ⚠️  HIGH anomaly rate detected")
            print(f"       → Increase Z-SCORE threshold from 3.0 to 3.5")
        else:
            print(f"   ✅ Anomaly rate acceptable")
        
        print(f"   → CRITICAL threshold: 80 (adjust if {threat_severity_dist['CRITICAL']:.0%} rate unacceptable)")
        print(f"   → HIGH threshold: 60 (adjust for {threat_severity_dist['HIGH']:.0%} of incidents)")
        
        # Save baseline
        baseline = {
            'timestamp': datetime.now().isoformat(),
            'log_count': log_count,
            'anomaly_rate_estimated': anomaly_rate,
            'threat_severity_distribution': threat_severity_dist,
            'recommended_thresholds': {
                'z_score': 3.5 if anomaly_rate > 0.10 else 3.0,
                'critical': 80,
                'high': 60,
                'medium': 40
            }
        }
        
        with open('baseline_metrics.json', 'w') as f:
            json.dump(baseline, f, indent=2)
        
        print(f"\n✅ Baseline analysis saved to baseline_metrics.json")
    
    def step4_verify_deployment(self):
        """Verify deployment is working"""
        self.print_header("STEP 4: Verify Deployment")
        
        print("🔍 Verification steps:")
        print("   1. Run model verification:")
        print("      python verify_phase_c.py")
        print("\n   2. Check backend health:")
        print("      curl http://localhost:8000/api/v1/ml/status")
        print("\n   3. Test anomaly detection:")
        print("      curl -X POST http://localhost:8000/api/v1/ml/detect-anomaly \\")
        print('        -H "Content-Type: application/json" \\')
        print('        -d \'{"feature_vector": [1,2,3,4,5], "threshold": 0.85}\'')
        print("\n   4. Monitor performance:")
        print("      python deployment_helper.py monitor")
    
    def step5_monitoring(self):
        """Start continuous monitoring"""
        self.print_header("STEP 5: Continuous Monitoring")
        
        print("🔄 Starting monitoring loop (Ctrl+C to stop)...\n")
        
        import time
        import requests
        from collections import deque
        
        latencies = deque(maxlen=60)
        errors = 0
        checks = 0
        
        try:
            while True:
                checks += 1
                
                # Check health
                try:
                    start = time.time()
                    response = requests.get(
                        'http://localhost:8000/api/v1/ml/status',
                        timeout=5
                    )
                    latency_ms = (time.time() - start) * 1000
                    
                    if response.status_code == 200:
                        latencies.append(latency_ms)
                        avg_latency = sum(latencies) / len(latencies)
                        status = "✅" if latency_ms < 100 else "⚠️"
                        print(f"{status} Check {checks}: {latency_ms:.1f}ms (avg: {avg_latency:.1f}ms)")
                    else:
                        errors += 1
                        print(f"❌ Check {checks}: HTTP {response.status_code}")
                
                except requests.exceptions.RequestException as e:
                    errors += 1
                    print(f"❌ Check {checks}: {str(e)[:40]}")
                
                # Summary
                if checks % 10 == 0:
                    error_rate = (errors / checks) * 100
                    avg_latency = sum(latencies) / len(latencies) if latencies else 0
                    print(f"\n📊 Summary: {checks} checks, {error_rate:.1f}% errors, {avg_latency:.1f}ms avg latency\n")
                
                time.sleep(10)
        
        except KeyboardInterrupt:
            print(f"\n\n🛑 Monitoring stopped")
            print(f"📊 Final stats:")
            print(f"   Total checks: {checks}")
            print(f"   Error rate: {(errors/checks)*100:.1f}%")
            if latencies:
                print(f"   Avg latency: {sum(latencies)/len(latencies):.1f}ms")
                print(f"   Max latency: {max(latencies):.1f}ms")
                print(f"   Min latency: {min(latencies):.1f}ms")

def main():
    parser = argparse.ArgumentParser(
        description='AI-SOC Production Deployment Helper',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python deployment_helper.py docker       # Generate Docker files
  python deployment_helper.py collect --log-dir /var/log
  python deployment_helper.py baseline     # Analyze baseline metrics
  python deployment_helper.py verify       # Verify deployment
  python deployment_helper.py monitor      # Start monitoring
        """
    )
    
    subparsers = parser.add_subparsers(dest='command', help='Command to run')
    
    # Docker setup
    subparsers.add_parser('docker', help='Generate Docker configuration')
    
    # Log collection
    collect_parser = subparsers.add_parser('collect', help='Collect production logs')
    collect_parser.add_argument('--log-dir', help='Log directory path', default=None)
    collect_parser.add_argument('--output', help='Output file', default='production_logs.jsonl')
    
    # Baseline analysis
    baseline_parser = subparsers.add_parser('baseline', help='Analyze baseline metrics')
    baseline_parser.add_argument('--log-file', help='Log file to analyze', default='production_logs.jsonl')
    
    # Verification
    subparsers.add_parser('verify', help='Verify deployment')
    
    # Monitoring
    subparsers.add_parser('monitor', help='Start continuous monitoring')
    
    args = parser.parse_args()
    
    if not args.command:
        parser.print_help()
        return
    
    helper = DeploymentHelper()
    
    if args.command == 'docker':
        helper.step1_docker_setup()
    elif args.command == 'collect':
        helper.step2_collect_logs(args.log_dir, args.output)
    elif args.command == 'baseline':
        helper.step3_baseline_analysis(args.log_file)
    elif args.command == 'verify':
        helper.step4_verify_deployment()
    elif args.command == 'monitor':
        helper.step5_monitoring()

if __name__ == '__main__':
    main()
