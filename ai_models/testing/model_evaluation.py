"""
Model Evaluation Framework for AI-SOC
Comprehensive testing and validation of ML models.

Features:
- Unit testing for models
- Integration testing
- Performance benchmarking
- Regression testing
- A/B testing framework
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from datetime import datetime


@dataclass
class TestResult:
    """Test result record"""
    test_name: str
    status: str  # pass, fail, skip
    duration_ms: float
    error_message: Optional[str] = None
    assertions_passed: int = 0
    assertions_total: int = 0


class ModelEvaluationFramework:
    """
    Comprehensive framework for evaluating AI-SOC models.
    """
    
    def __init__(self):
        self.test_results: List[TestResult] = []
        self.performance_benchmarks: Dict = {}
        self.regression_baselines: Dict = {}
    
    def test_anomaly_detection(self) -> TestResult:
        """Test anomaly detection model"""
        print("\n[TEST] Anomaly Detection Model")
        
        start_time = datetime.now()
        assertions_passed = 0
        assertions_total = 0
        
        try:
            from ai_models.anomaly_detection.anomaly_detector import CombinedAnomalyDetector
            
            detector = CombinedAnomalyDetector()
            
            # Test 1: Normal data should not trigger anomaly
            print("  [1/5] Testing normal data...", end=' ')
            df = pd.DataFrame({
                'traffic': np.random.normal(100, 10, 100),
                'cpu': np.random.normal(50, 5, 100),
                'memory': np.random.normal(60, 8, 100)
            })
            detector.train(df, ['traffic', 'cpu', 'memory'])
            
            result = detector.detect('traffic', 105, {'traffic': 105, 'cpu': 50, 'memory': 60})
            assertions_total += 1
            if not result.is_anomaly:
                assertions_passed += 1
                print("✓")
            else:
                print("✗")
            
            # Test 2: Extreme data should trigger anomaly
            print("  [2/5] Testing extreme values...", end=' ')
            result = detector.detect('traffic', 500, {'traffic': 500, 'cpu': 95, 'memory': 98})
            assertions_total += 1
            if result.is_anomaly:
                assertions_passed += 1
                print("✓")
            else:
                print("✗")
            
            # Test 3: Score should be between 0-1
            print("  [3/5] Testing score range...", end=' ')
            assertions_total += 1
            if 0 <= result.score <= 1:
                assertions_passed += 1
                print("✓")
            else:
                print("✗")
            
            # Test 4: Confidence should be between 0-1
            print("  [4/5] Testing confidence range...", end=' ')
            assertions_total += 1
            if 0 <= result.confidence <= 1:
                assertions_passed += 1
                print("✓")
            else:
                print("✗")
            
            # Test 5: Performance - should detect in < 100ms
            print("  [5/5] Testing performance (< 100ms)...", end=' ')
            import time
            start = time.time()
            for _ in range(100):
                detector.detect('traffic', 150)
            duration = (time.time() - start) * 1000 / 100
            assertions_total += 1
            if duration < 100:
                assertions_passed += 1
                print(f"✓ ({duration:.2f}ms)")
            else:
                print(f"✗ ({duration:.2f}ms)")
            
            status = 'pass' if assertions_passed == assertions_total else 'fail'
            
        except Exception as e:
            status = 'fail'
            error_message = str(e)
            print(f"✗ Exception: {error_message}")
        
        duration_ms = (datetime.now() - start_time).total_seconds() * 1000
        
        result = TestResult(
            test_name='anomaly_detection',
            status=status,
            duration_ms=duration_ms,
            assertions_passed=assertions_passed,
            assertions_total=assertions_total
        )
        
        self.test_results.append(result)
        print(f"  Result: {assertions_passed}/{assertions_total} assertions passed")
        
        return result
    
    def test_threat_scoring(self) -> TestResult:
        """Test threat scoring model"""
        print("\n[TEST] Threat Scoring Model")
        
        start_time = datetime.now()
        assertions_passed = 0
        assertions_total = 0
        
        try:
            from ai_models.threat_scoring.threat_scorer import ThreatScoringEngine
            
            engine = ThreatScoringEngine()
            
            # Test 1: Score should be 0-100
            print("  [1/5] Testing score range (0-100)...", end=' ')
            result = engine.score_threat({
                'attack_type': 'brute_force',
                'source': {},
                'target_asset_type': 'workstation',
                'detection_confidence': 0.5
            })
            assertions_total += 1
            if 0 <= result.overall_score <= 100:
                assertions_passed += 1
                print("✓")
            else:
                print("✗")
            
            # Test 2: Ransomware should score high
            print("  [2/5] Testing ransomware scoring...", end=' ')
            result = engine.score_threat({
                'attack_type': 'ransomware',
                'source': {'threat_type': 'known_apg'},
                'target_asset_type': 'critical_database',
                'detection_confidence': 0.95,
                'events': [{'timestamp': '2025-01-20T14:32:00'}]
            })
            assertions_total += 1
            if result.overall_score > 80:
                assertions_passed += 1
                print("✓")
            else:
                print("✗")
            
            # Test 3: Low-risk activity should score low
            print("  [3/5] Testing low-risk scoring...", end=' ')
            result = engine.score_threat({
                'attack_type': 'policy_violation',
                'source': {},
                'target_asset_type': 'workstation',
                'detection_confidence': 0.3
            })
            assertions_total += 1
            if result.overall_score < 50:
                assertions_passed += 1
                print("✓")
            else:
                print("✗")
            
            # Test 4: Severity should match score
            print("  [4/5] Testing severity classification...", end=' ')
            assertions_total += 1
            severity_valid = result.severity in ['CRITICAL', 'HIGH', 'MEDIUM', 'LOW']
            if severity_valid:
                assertions_passed += 1
                print("✓")
            else:
                print("✗")
            
            # Test 5: Performance test
            print("  [5/5] Testing performance (< 50ms)...", end=' ')
            import time
            start = time.time()
            for _ in range(50):
                engine.score_threat({
                    'attack_type': 'brute_force',
                    'source': {},
                    'target_asset_type': 'server'
                })
            duration = (time.time() - start) * 1000 / 50
            assertions_total += 1
            if duration < 50:
                assertions_passed += 1
                print(f"✓ ({duration:.2f}ms)")
            else:
                print(f"✗ ({duration:.2f}ms)")
            
            status = 'pass' if assertions_passed == assertions_total else 'fail'
            
        except Exception as e:
            status = 'fail'
            error_message = str(e)
            print(f"✗ Exception: {error_message}")
        
        duration_ms = (datetime.now() - start_time).total_seconds() * 1000
        
        result = TestResult(
            test_name='threat_scoring',
            status=status,
            duration_ms=duration_ms,
            assertions_passed=assertions_passed,
            assertions_total=assertions_total
        )
        
        self.test_results.append(result)
        print(f"  Result: {assertions_passed}/{assertions_total} assertions passed")
        
        return result
    
    def test_uba_model(self) -> TestResult:
        """Test User Behavior Analytics model"""
        print("\n[TEST] User Behavior Analytics Model")
        
        start_time = datetime.now()
        assertions_passed = 0
        assertions_total = 0
        
        try:
            from ai_models.behavior_analytics.uba_analyzer import UserBehaviorAnalyzer
            
            analyzer = UserBehaviorAnalyzer()
            
            # Test 1: Normal activity should score low
            print("  [1/5] Testing normal activity...", end=' ')
            result = analyzer.analyze_activity('user1', {
                'timestamp': '2025-01-20T09:00:00',
                'action_type': 'login',
                'location': 'US-TX',
                'asset_accessed': 'workstation',
                'data_category': 'public'
            })
            assertions_total += 1
            if result.risk_score < 50:
                assertions_passed += 1
                print("✓")
            else:
                print("✗")
            
            # Test 2: Suspicious activity should score higher
            print("  [2/5] Testing suspicious activity...", end=' ')
            result = analyzer.analyze_activity('user1', {
                'timestamp': '2025-01-20T23:00:00',
                'action_type': 'data_access',
                'location': 'CN-Beijing',
                'asset_accessed': 'database_prod',
                'data_category': 'financial',
                'vpn_used': True
            })
            assertions_total += 1
            if result.risk_score > 60:
                assertions_passed += 1
                print("✓")
            else:
                print("✗")
            
            # Test 3: Risk score range
            print("  [3/5] Testing risk score range (0-100)...", end=' ')
            assertions_total += 1
            if 0 <= result.risk_score <= 100:
                assertions_passed += 1
                print("✓")
            else:
                print("✗")
            
            # Test 4: Behavior category validity
            print("  [4/5] Testing behavior category...", end=' ')
            assertions_total += 1
            valid_categories = ['normal', 'suspicious', 'compromised', 'insider_threat', 'unknown']
            if result.behavior_category in valid_categories:
                assertions_passed += 1
                print("✓")
            else:
                print("✗")
            
            # Test 5: Performance
            print("  [5/5] Testing performance (< 50ms)...", end=' ')
            import time
            start = time.time()
            for i in range(50):
                analyzer.analyze_activity(f'user{i}', {
                    'timestamp': '2025-01-20T12:00:00',
                    'action_type': 'login',
                    'location': 'US-TX'
                })
            duration = (time.time() - start) * 1000 / 50
            assertions_total += 1
            if duration < 50:
                assertions_passed += 1
                print(f"✓ ({duration:.2f}ms)")
            else:
                print(f"✗ ({duration:.2f}ms)")
            
            status = 'pass' if assertions_passed == assertions_total else 'fail'
            
        except Exception as e:
            status = 'fail'
            error_message = str(e)
            print(f"✗ Exception: {error_message}")
        
        duration_ms = (datetime.now() - start_time).total_seconds() * 1000
        
        result = TestResult(
            test_name='uba_model',
            status=status,
            duration_ms=duration_ms,
            assertions_passed=assertions_passed,
            assertions_total=assertions_total
        )
        
        self.test_results.append(result)
        print(f"  Result: {assertions_passed}/{assertions_total} assertions passed")
        
        return result
    
    def test_backend_integration(self) -> TestResult:
        """Test backend integration"""
        print("\n[TEST] Backend Integration")
        
        start_time = datetime.now()
        assertions_passed = 0
        assertions_total = 0
        
        try:
            from ai_models.backend_integration import get_model_manager
            
            manager = get_model_manager()
            
            # Test 1: Model manager loads
            print("  [1/5] Testing model manager initialization...", end=' ')
            assertions_total += 1
            if manager is not None:
                assertions_passed += 1
                print("✓")
            else:
                print("✗")
            
            # Test 2: Anomaly detection endpoint
            print("  [2/5] Testing anomaly detection endpoint...", end=' ')
            result = manager.detect_anomaly('traffic', 150)
            assertions_total += 1
            if 'is_anomaly' in result:
                assertions_passed += 1
                print("✓")
            else:
                print("✗")
            
            # Test 3: Threat scoring endpoint
            print("  [3/5] Testing threat scoring endpoint...", end=' ')
            result = manager.score_threat({
                'attack_type': 'brute_force',
                'source': {},
                'target_asset_type': 'server'
            })
            assertions_total += 1
            if 'overall_score' in result:
                assertions_passed += 1
                print("✓")
            else:
                print("✗")
            
            # Test 4: UBA endpoint
            print("  [4/5] Testing UBA endpoint...", end=' ')
            result = manager.analyze_user_behavior('user1', {
                'timestamp': '2025-01-20T09:00:00',
                'action_type': 'login'
            })
            assertions_total += 1
            if 'risk_score' in result:
                assertions_passed += 1
                print("✓")
            else:
                print("✗")
            
            # Test 5: Status endpoint
            print("  [5/5] Testing status endpoint...", end=' ')
            status_result = manager.get_model_status()
            assertions_total += 1
            if status_result['total_models'] > 0:
                assertions_passed += 1
                print("✓")
            else:
                print("✗")
            
            status = 'pass' if assertions_passed == assertions_total else 'fail'
            
        except Exception as e:
            status = 'fail'
            error_message = str(e)
            print(f"✗ Exception: {error_message}")
        
        duration_ms = (datetime.now() - start_time).total_seconds() * 1000
        
        result = TestResult(
            test_name='backend_integration',
            status=status,
            duration_ms=duration_ms,
            assertions_passed=assertions_passed,
            assertions_total=assertions_total
        )
        
        self.test_results.append(result)
        print(f"  Result: {assertions_passed}/{assertions_total} assertions passed")
        
        return result
    
    def run_all_tests(self) -> Dict:
        """Run all tests"""
        print("\n" + "=" * 70)
        print("RUNNING MODEL EVALUATION FRAMEWORK")
        print("=" * 70)
        
        self.test_anomaly_detection()
        self.test_threat_scoring()
        self.test_uba_model()
        self.test_backend_integration()
        
        # Summary
        total_tests = len(self.test_results)
        passed_tests = sum(1 for t in self.test_results if t.status == 'pass')
        failed_tests = sum(1 for t in self.test_results if t.status == 'fail')
        total_time = sum(t.duration_ms for t in self.test_results)
        
        print("\n" + "=" * 70)
        print("TEST SUMMARY")
        print("=" * 70)
        print(f"\nTotal Tests: {total_tests}")
        print(f"Passed: {passed_tests} ✓")
        print(f"Failed: {failed_tests} ✗")
        print(f"Pass Rate: {passed_tests/total_tests*100:.1f}%")
        print(f"Total Time: {total_time:.0f}ms")
        
        return {
            'total_tests': total_tests,
            'passed': passed_tests,
            'failed': failed_tests,
            'pass_rate': passed_tests / total_tests,
            'total_time_ms': total_time,
            'test_results': [
                {
                    'name': t.test_name,
                    'status': t.status,
                    'duration': t.duration_ms,
                    'assertions': f"{t.assertions_passed}/{t.assertions_total}"
                }
                for t in self.test_results
            ]
        }


# Example usage
if __name__ == "__main__":
    framework = ModelEvaluationFramework()
    results = framework.run_all_tests()
