"""
Backend Integration Module for AI-SOC ML Models
Integrates ML models with FastAPI backend for real-time threat detection.

Features:
- Model loading and caching
- Real-time inference
- Batch scoring
- Model management APIs
- Performance monitoring
"""

from typing import Dict, List, Optional
from datetime import datetime
import asyncio


class MLModelManager:
    """
    Manages ML model lifecycle in the backend.
    """
    
    def __init__(self):
        self.models = {}
        self.model_performance = {}
        self.inference_cache = {}
        
    def load_models(self):
        """Load all trained models"""
        try:
            from ai_models.anomaly_detection.anomaly_detector import CombinedAnomalyDetector
            from ai_models.threat_scoring.threat_scorer import ThreatScoringEngine
            from ai_models.behavior_analytics.uba_analyzer import UserBehaviorAnalyzer
            
            print("[ML] Loading models...")
            
            self.models['anomaly_detector'] = CombinedAnomalyDetector()
            self.models['threat_scorer'] = ThreatScoringEngine()
            self.models['uba_analyzer'] = UserBehaviorAnalyzer()
            
            print("[ML] ✓ All models loaded successfully")
            return True
        except Exception as e:
            print(f"[ML] ✗ Failed to load models: {str(e)}")
            return False
    
    def detect_anomaly(self, feature_name: str, value: float,
                      multivariate_data: Optional[Dict] = None) -> Dict:
        """
        Detect anomalies in real-time.
        
        Args:
            feature_name: Feature name
            value: Feature value
            multivariate_data: Optional multivariate data
            
        Returns:
            Detection result
        """
        detector = self.models.get('anomaly_detector')
        if not detector:
            return {'error': 'Anomaly detector not loaded'}
        
        try:
            result = detector.detect(feature_name, value, multivariate_data)
            
            return {
                'is_anomaly': result.is_anomaly,
                'score': result.score,
                'confidence': result.confidence,
                'method': result.method,
                'reason': result.reason,
                'threshold': result.threshold
            }
        except Exception as e:
            return {'error': str(e)}
    
    def score_threat(self, threat_data: Dict) -> Dict:
        """
        Score threat severity.
        
        Args:
            threat_data: Threat information
            
        Returns:
            Threat score result
        """
        scorer = self.models.get('threat_scorer')
        if not scorer:
            return {'error': 'Threat scorer not loaded'}
        
        try:
            result = scorer.score_threat(threat_data)
            
            return {
                'overall_score': result.overall_score,
                'severity': result.severity,
                'risk_level': result.risk_level,
                'factors': result.factors,
                'confidence': result.confidence,
                'recommendation': result.recommendation,
                'escalation_required': result.escalation_required,
                'predicted_impact': result.predicted_impact
            }
        except Exception as e:
            return {'error': str(e)}
    
    def analyze_user_behavior(self, user_id: str, activity: Dict) -> Dict:
        """
        Analyze user behavior for anomalies and threats.
        
        Args:
            user_id: User identifier
            activity: User activity data
            
        Returns:
            Behavior analysis result
        """
        analyzer = self.models.get('uba_analyzer')
        if not analyzer:
            return {'error': 'UBA analyzer not loaded'}
        
        try:
            result = analyzer.analyze_activity(user_id, activity)
            
            return {
                'user_id': result.user_id,
                'risk_score': result.risk_score,
                'is_anomalous': result.is_anomalous,
                'behavior_category': result.behavior_category,
                'risk_factors': result.risk_factors,
                'confidence': result.confidence,
                'recommendation': result.recommendation,
                'affected_systems': result.affected_systems,
                'timeline': result.timeline
            }
        except Exception as e:
            return {'error': str(e)}
    
    def detect_insider_threats(self, lookback_hours: int = 24) -> List[Dict]:
        """Detect insider threats"""
        analyzer = self.models.get('uba_analyzer')
        if not analyzer:
            return []
        
        try:
            return analyzer.detect_insider_threats(lookback_hours)
        except Exception as e:
            print(f"[ML] Error detecting insider threats: {str(e)}")
            return []
    
    def detect_compromised_accounts(self, lookback_hours: int = 6) -> List[Dict]:
        """Detect compromised user accounts"""
        analyzer = self.models.get('uba_analyzer')
        if not analyzer:
            return []
        
        try:
            return analyzer.detect_compromised_accounts(lookback_hours)
        except Exception as e:
            print(f"[ML] Error detecting compromised accounts: {str(e)}")
            return []
    
    def get_model_status(self) -> Dict:
        """Get status of all models"""
        return {
            'loaded_models': list(self.models.keys()),
            'total_models': len(self.models),
            'timestamp': datetime.now().isoformat(),
            'inference_cache_size': len(self.inference_cache)
        }


# Global model manager instance
_model_manager: Optional[MLModelManager] = None


def get_model_manager() -> MLModelManager:
    """Get or create model manager instance"""
    global _model_manager
    
    if _model_manager is None:
        _model_manager = MLModelManager()
        _model_manager.load_models()
    
    return _model_manager


# FastAPI integration functions for backend/app/main.py

def register_ml_routes(app):
    """
    Register ML model API endpoints to FastAPI app.
    
    Usage in backend/app/main.py:
        from ai_models.backend_integration import register_ml_routes
        register_ml_routes(app)
    """
    
    @app.post("/api/v1/ml/detect-anomaly")
    async def detect_anomaly_endpoint(request: Dict):
        """Detect anomalies in real-time"""
        manager = get_model_manager()
        
        result = manager.detect_anomaly(
            request.get('feature_name'),
            request.get('value'),
            request.get('multivariate_data')
        )
        
        return result
    
    @app.post("/api/v1/ml/score-threat")
    async def score_threat_endpoint(request: Dict):
        """Score threat severity"""
        manager = get_model_manager()
        
        result = manager.score_threat(request.get('threat_data', {}))
        
        return result
    
    @app.post("/api/v1/ml/analyze-behavior")
    async def analyze_behavior_endpoint(request: Dict):
        """Analyze user behavior"""
        manager = get_model_manager()
        
        result = manager.analyze_user_behavior(
            request.get('user_id'),
            request.get('activity', {})
        )
        
        return result
    
    @app.get("/api/v1/ml/insider-threats")
    async def get_insider_threats_endpoint():
        """Get detected insider threats"""
        manager = get_model_manager()
        threats = manager.detect_insider_threats()
        
        return {
            'threats': threats,
            'count': len(threats),
            'timestamp': datetime.now().isoformat()
        }
    
    @app.get("/api/v1/ml/compromised-accounts")
    async def get_compromised_accounts_endpoint():
        """Get detected compromised accounts"""
        manager = get_model_manager()
        accounts = manager.detect_compromised_accounts()
        
        return {
            'accounts': accounts,
            'count': len(accounts),
            'timestamp': datetime.now().isoformat()
        }
    
    @app.get("/api/v1/ml/status")
    async def get_ml_status_endpoint():
        """Get ML models status"""
        manager = get_model_manager()
        return manager.get_model_status()
    
    print("[API] ML routes registered successfully")


# Example usage and testing
if __name__ == "__main__":
    print("=" * 70)
    print("ML BACKEND INTEGRATION - DEMONSTRATION")
    print("=" * 70)
    
    # Initialize model manager
    manager = get_model_manager()
    
    # Test anomaly detection
    print("\n[TEST 1] Anomaly Detection")
    anomaly_result = manager.detect_anomaly(
        'network_traffic',
        500,  # High value
        {
            'network_traffic': 500,
            'cpu_usage': 85,
            'memory_usage': 92
        }
    )
    print(f"Result: {anomaly_result}")
    
    # Test threat scoring
    print("\n[TEST 2] Threat Scoring")
    threat_result = manager.score_threat({
        'attack_type': 'ransomware',
        'source': {'threat_type': 'known_apg', 'country': 'russia'},
        'target_asset_type': 'critical_database',
        'internet_facing': True,
        'events': [
            {'timestamp': '2025-01-20T14:32:00'},
            {'timestamp': '2025-01-20T14:32:05'}
        ],
        'data_type': 'financial',
        'detection_confidence': 0.95,
        'target_privilege': 'admin'
    })
    print(f"Result: Overall Score = {threat_result.get('overall_score'):.1f}, "
          f"Severity = {threat_result.get('severity')}")
    
    # Test UBA
    print("\n[TEST 3] User Behavior Analysis")
    behavior_result = manager.analyze_user_behavior(
        'john_smith',
        {
            'timestamp': '2025-01-20T23:45:00',
            'action_type': 'data_access',
            'location': 'CN-Beijing',
            'asset_accessed': 'database_prod',
            'data_category': 'financial',
            'vpn_used': True,
            'vpn_location': 'CN'
        }
    )
    print(f"Result: Risk Score = {behavior_result.get('risk_score'):.1f}, "
          f"Category = {behavior_result.get('behavior_category')}")
    
    # Get model status
    print("\n[STATUS] Model Manager Status")
    status = manager.get_model_status()
    print(f"Loaded models: {status['loaded_models']}")
    print(f"Total models: {status['total_models']}")
