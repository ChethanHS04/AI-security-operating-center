"""
User Behavior Analytics (UBA) Module for AI-SOC
Detects insider threats and compromised accounts using behavioral analytics.

Features:
- User baseline behavior learning
- Abnormal activity detection
- Risk scoring for user actions
- Insider threat prediction
- Account compromise detection
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Optional, Tuple
from dataclasses import dataclass
from datetime import datetime, timedelta
from collections import defaultdict


@dataclass
class UserBehaviorScore:
    """User behavior analysis result"""
    user_id: str
    risk_score: float  # 0-100
    is_anomalous: bool
    behavior_category: str  # normal, suspicious, compromised, insider_threat
    risk_factors: Dict[str, float]
    confidence: float
    recommendation: str
    affected_systems: List[str]
    timeline: List[Dict]


class UserBehaviorBaseline:
    """
    Learns and maintains user behavior baselines.
    """
    
    def __init__(self, learning_period_days: int = 30):
        self.learning_period_days = learning_period_days
        self.baselines: Dict[str, Dict] = {}
        self.activity_history: Dict[str, List[Dict]] = defaultdict(list)
    
    def add_activity(self, user_id: str, activity: Dict):
        """Record user activity"""
        activity['timestamp'] = activity.get('timestamp', datetime.now().isoformat())
        self.activity_history[user_id].append(activity)
    
    def learn_baseline(self, user_id: str, activities: List[Dict]):
        """
        Learn baseline behavior from historical activities.
        
        Args:
            user_id: User identifier
            activities: List of historical activities
        """
        if not activities:
            return
        
        # Time-based patterns
        timestamps = [datetime.fromisoformat(a['timestamp']) for a in activities 
                     if 'timestamp' in a]
        
        if timestamps:
            hours = [t.hour for t in timestamps]
            days_of_week = [t.weekday() for t in timestamps]
            
            self.baselines[user_id] = {
                'typical_hours': list(set(hours)),  # Hours user is active
                'typical_days': list(set(days_of_week)),  # Days user is active
                'avg_login_count': len(timestamps) / max(len(set(days_of_week)), 1),
                'avg_logout_time': 17,  # Default to 5 PM
            }
        
        # Location patterns
        locations = set(a.get('location', 'unknown') for a in activities)
        self.baselines[user_id]['typical_locations'] = list(locations)
        
        # Access patterns
        self.baselines[user_id]['typical_assets'] = set(
            a.get('asset_accessed', 'unknown') for a in activities
        )
        
        # Data access patterns
        self.baselines[user_id]['typical_data_categories'] = set(
            a.get('data_category', 'unknown') for a in activities
        )
    
    def get_baseline(self, user_id: str) -> Optional[Dict]:
        """Get user's baseline behavior"""
        return self.baselines.get(user_id)


class UserBehaviorAnalyzer:
    """
    Analyzes user activities against learned baselines.
    Detects anomalies, insider threats, and account compromise.
    """
    
    # Risk factor weights
    RISK_FACTORS = {
        'unusual_time': 0.10,
        'unusual_location': 0.12,
        'unusual_asset': 0.14,
        'data_access_spike': 0.15,
        'lateral_movement': 0.16,
        'failed_logins': 0.12,
        'privilege_escalation': 0.14,
        'data_exfiltration': 0.18,
        'after_hours_access': 0.11,
        'vpn_usage_change': 0.10
    }
    
    def __init__(self):
        self.baseline = UserBehaviorBaseline()
        self.analysis_history: List[Dict] = []
        self.alert_threshold = 0.7  # Risk score threshold for alerts
    
    def train_user(self, user_id: str, historical_data: List[Dict]):
        """Train baseline for a user"""
        self.baseline.learn_baseline(user_id, historical_data)
    
    def analyze_activity(self, user_id: str, activity: Dict) -> UserBehaviorScore:
        """
        Analyze single user activity.
        
        Args:
            user_id: User identifier
            activity: Activity dictionary with:
                - timestamp: ISO format timestamp
                - action_type: type of activity (login, data_access, etc.)
                - asset_accessed: what asset was accessed
                - location: geographic location
                - ip_address: source IP
                - data_category: type of data accessed
                
        Returns:
            UserBehaviorScore with analysis
        """
        user_baseline = self.baseline.get_baseline(user_id)
        if not user_baseline:
            # No baseline learned yet
            return UserBehaviorScore(
                user_id=user_id,
                risk_score=20,
                is_anomalous=False,
                behavior_category='unknown',
                risk_factors={},
                confidence=0.3,
                recommendation='User baseline still learning',
                affected_systems=[],
                timeline=[]
            )
        
        risk_factors = {}
        
        # 1. Unusual time analysis
        activity_time = datetime.fromisoformat(activity.get('timestamp', datetime.now().isoformat()))
        hour = activity_time.hour
        day_of_week = activity_time.weekday()
        
        risk_factors['unusual_time'] = self._score_unusual_time(
            hour, day_of_week, user_baseline
        )
        
        # 2. Unusual location analysis
        location = activity.get('location', 'unknown')
        risk_factors['unusual_location'] = self._score_unusual_location(
            location, user_baseline
        )
        
        # 3. Unusual asset access
        asset = activity.get('asset_accessed', 'unknown')
        risk_factors['unusual_asset'] = self._score_unusual_asset(
            asset, user_baseline
        )
        
        # 4. Data access spike
        data_category = activity.get('data_category', 'unknown')
        risk_factors['data_access_spike'] = self._score_data_access_spike(
            user_id, data_category
        )
        
        # 5. Lateral movement
        risk_factors['lateral_movement'] = self._score_lateral_movement(
            user_id, asset
        )
        
        # 6. Failed logins
        risk_factors['failed_logins'] = 40.0 if activity.get('failed_login', False) else 0.0
        
        # 7. Privilege escalation
        is_privileged = activity.get('privilege_level') == 'admin'
        risk_factors['privilege_escalation'] = 50.0 if is_privileged else 0.0
        
        # 8. Data exfiltration risk
        risk_factors['data_exfiltration'] = self._score_exfiltration_risk(activity)
        
        # 9. After-hours access
        risk_factors['after_hours_access'] = 30.0 if hour < 6 or hour > 22 else 0.0
        
        # 10. VPN usage change
        risk_factors['vpn_usage_change'] = self._score_vpn_change(user_id, activity)
        
        # Calculate overall risk score
        overall_score = sum(risk_factors.get(k, 0) * (self.RISK_FACTORS.get(k, 0) / 0.10)
                           for k in self.RISK_FACTORS.keys())
        overall_score = min(100, overall_score)
        
        # Determine behavior category
        behavior_category = self._classify_behavior(overall_score, activity, risk_factors)
        
        # Generate recommendation
        recommendation = self._generate_recommendation(behavior_category, risk_factors, user_id)
        
        # Affected systems
        affected_systems = [asset] if asset != 'unknown' else []
        
        # Build timeline
        timeline = self._build_timeline(user_id, activity)
        
        result = UserBehaviorScore(
            user_id=user_id,
            risk_score=overall_score,
            is_anomalous=overall_score > 60,
            behavior_category=behavior_category,
            risk_factors=risk_factors,
            confidence=0.85,
            recommendation=recommendation,
            affected_systems=affected_systems,
            timeline=timeline
        )
        
        # Record analysis
        self.analysis_history.append({
            'timestamp': datetime.now().isoformat(),
            'user_id': user_id,
            'risk_score': overall_score,
            'category': behavior_category
        })
        
        return result
    
    def _score_unusual_time(self, hour: int, day_of_week: int, baseline: Dict) -> float:
        """Score risk of activity at unusual time"""
        typical_hours = baseline.get('typical_hours', list(range(24)))
        typical_days = baseline.get('typical_days', list(range(7)))
        
        is_unusual_hour = hour not in typical_hours
        is_unusual_day = day_of_week not in typical_days
        
        if is_unusual_hour and is_unusual_day:
            return 75.0
        elif is_unusual_hour or is_unusual_day:
            return 40.0
        else:
            return 0.0
    
    def _score_unusual_location(self, location: str, baseline: Dict) -> float:
        """Score risk of activity from unusual location"""
        typical_locations = baseline.get('typical_locations', [])
        
        if location == 'unknown':
            return 0.0
        elif location not in typical_locations:
            # Check if international
            if self._is_international_location(location):
                return 80.0
            else:
                return 40.0
        else:
            return 0.0
    
    def _is_international_location(self, location: str) -> bool:
        """Check if location is international (high-risk)"""
        high_risk_countries = ['CN', 'RU', 'IR', 'KP', 'SY']  # ISO codes
        return any(location.upper().endswith(c) for c in high_risk_countries)
    
    def _score_unusual_asset(self, asset: str, baseline: Dict) -> float:
        """Score risk of accessing unusual asset"""
        typical_assets = baseline.get('typical_assets', set())
        
        if asset not in typical_assets:
            # Critical assets always higher risk
            critical_assets = ['domain_controller', 'database_prod', 'exchange_server']
            if any(c in asset.lower() for c in critical_assets):
                return 70.0
            else:
                return 35.0
        else:
            return 0.0
    
    def _score_data_access_spike(self, user_id: str, data_category: str) -> float:
        """Score risk of data access spike"""
        # Check recent access pattern
        recent_accesses = [a for a in self.baseline.activity_history.get(user_id, [])
                          if 'timestamp' in a]
        
        # Count accesses in last hour
        cutoff = datetime.now() - timedelta(hours=1)
        recent_count = sum(1 for a in recent_accesses
                          if datetime.fromisoformat(a['timestamp']) > cutoff)
        
        if recent_count > 20:  # > 20 accesses in 1 hour
            return 80.0
        elif recent_count > 10:
            return 50.0
        else:
            return 0.0
    
    def _score_lateral_movement(self, user_id: str, asset: str) -> float:
        """Score risk of lateral movement"""
        # Check if accessing unusual number of systems
        user_history = self.baseline.activity_history.get(user_id, [])
        recent_assets = set(a.get('asset_accessed') for a in user_history[-10:])
        
        if len(recent_assets) > 5:
            return 70.0
        elif len(recent_assets) > 3:
            return 40.0
        else:
            return 0.0
    
    def _score_exfiltration_risk(self, activity: Dict) -> float:
        """Score data exfiltration risk"""
        risk_score = 0.0
        
        # Large volume transfer
        if activity.get('data_volume_mb', 0) > 1000:
            risk_score += 60.0
        elif activity.get('data_volume_mb', 0) > 100:
            risk_score += 30.0
        
        # Sensitive data access
        data_types = ['pii', 'financial', 'medical', 'trade_secret']
        if any(dt in activity.get('data_category', '').lower() for dt in data_types):
            risk_score += 40.0
        
        # Unusual destination
        if activity.get('destination_type') == 'external':
            risk_score += 50.0
        
        return min(100, risk_score)
    
    def _score_vpn_change(self, user_id: str, activity: Dict) -> float:
        """Score VPN usage changes"""
        uses_vpn = activity.get('vpn_used', False)
        vpn_location = activity.get('vpn_location', 'unknown')
        
        if uses_vpn and vpn_location in ['CN', 'RU', 'IR']:
            return 70.0
        elif uses_vpn and self._is_international_location(vpn_location):
            return 40.0
        else:
            return 0.0
    
    def _classify_behavior(self, score: float, activity: Dict, 
                          risk_factors: Dict) -> str:
        """Classify user behavior category"""
        if score >= 80:
            return 'compromised'
        elif score >= 70:
            # Check for insider threat indicators
            if activity.get('action_type') == 'data_exfiltration':
                return 'insider_threat'
            return 'suspicious'
        elif score >= 50:
            return 'suspicious'
        else:
            return 'normal'
    
    def _generate_recommendation(self, category: str, risk_factors: Dict, 
                                user_id: str) -> str:
        """Generate actionable recommendation"""
        recommendations = {
            'compromised': f'CRITICAL: Account {user_id} likely compromised. Force password reset. Check for lateral movement.',
            'insider_threat': f'CRITICAL: Potential insider threat detected for {user_id}. Escalate to management. Review data access.',
            'suspicious': f'HIGH: Suspicious activity detected for {user_id}. Investigate recent actions. Consider MFA challenge.',
            'normal': f'Normal activity detected. Continue monitoring.'
        }
        
        return recommendations.get(category, 'Monitor user activity')
    
    def _build_timeline(self, user_id: str, activity: Dict) -> List[Dict]:
        """Build activity timeline"""
        user_activities = self.baseline.activity_history.get(user_id, [])[-10:]  # Last 10
        
        timeline = []
        for act in user_activities:
            timeline.append({
                'timestamp': act.get('timestamp', 'unknown'),
                'action': act.get('action_type', 'unknown'),
                'asset': act.get('asset_accessed', 'unknown')
            })
        
        # Add current activity
        timeline.append({
            'timestamp': activity.get('timestamp', datetime.now().isoformat()),
            'action': activity.get('action_type', 'unknown'),
            'asset': activity.get('asset_accessed', 'unknown')
        })
        
        return timeline
    
    def detect_insider_threats(self, lookback_hours: int = 24) -> List[Dict]:
        """
        Detect potential insider threats from recent analysis.
        
        Args:
            lookback_hours: How far back to analyze
            
        Returns:
            List of potential insider threat incidents
        """
        threats = []
        cutoff = datetime.now() - timedelta(hours=lookback_hours)
        
        recent_analysis = [a for a in self.analysis_history
                          if datetime.fromisoformat(a['timestamp']) > cutoff]
        
        user_scores = defaultdict(list)
        for analysis in recent_analysis:
            user_id = analysis['user_id']
            user_scores[user_id].append(analysis['risk_score'])
        
        for user_id, scores in user_scores.items():
            avg_score = np.mean(scores)
            max_score = np.max(scores)
            
            if max_score >= 80 or (avg_score >= 70 and len(scores) > 3):
                threats.append({
                    'user_id': user_id,
                    'avg_risk_score': avg_score,
                    'max_risk_score': max_score,
                    'suspicious_activity_count': len(scores),
                    'threat_type': 'insider_threat',
                    'recommended_action': 'Investigate immediately'
                })
        
        return threats
    
    def detect_compromised_accounts(self, lookback_hours: int = 6) -> List[Dict]:
        """
        Detect likely compromised user accounts.
        
        Args:
            lookback_hours: How far back to analyze
            
        Returns:
            List of potentially compromised accounts
        """
        compromised = []
        cutoff = datetime.now() - timedelta(hours=lookback_hours)
        
        recent_analysis = [a for a in self.analysis_history
                          if datetime.fromisoformat(a['timestamp']) > cutoff
                          and a['category'] == 'compromised']
        
        user_incidents = defaultdict(int)
        for analysis in recent_analysis:
            user_incidents[analysis['user_id']] += 1
        
        for user_id, incident_count in user_incidents.items():
            if incident_count >= 2:  # Multiple suspicious activities
                compromised.append({
                    'user_id': user_id,
                    'compromise_confidence': min(100, incident_count * 30),
                    'incident_count': incident_count,
                    'recommended_action': 'Reset credentials and monitor'
                })
        
        return compromised


# Example usage
if __name__ == "__main__":
    print("=" * 60)
    print("USER BEHAVIOR ANALYTICS (UBA) - DEMONSTRATION")
    print("=" * 60)
    
    analyzer = UserBehaviorAnalyzer()
    
    # Train user with normal behavior
    print("\n[TRAINING] Learning baseline for user john_smith...")
    normal_activities = [
        {'timestamp': '2025-01-19T09:00:00', 'action_type': 'login', 'location': 'US-TX',
         'asset_accessed': 'workstation_001', 'data_category': 'public'},
        {'timestamp': '2025-01-19T10:30:00', 'action_type': 'data_access', 'location': 'US-TX',
         'asset_accessed': 'file_server', 'data_category': 'internal'},
        {'timestamp': '2025-01-19T14:00:00', 'action_type': 'email_access', 'location': 'US-TX',
         'asset_accessed': 'exchange_server', 'data_category': 'communication'},
        {'timestamp': '2025-01-19T17:30:00', 'action_type': 'logout', 'location': 'US-TX',
         'asset_accessed': 'workstation_001', 'data_category': 'public'},
    ]
    
    analyzer.train_user('john_smith', normal_activities)
    
    # Test normal activity
    print("\n[TEST 1] Normal activity at usual time...")
    normal_activity = {
        'timestamp': '2025-01-20T09:15:00',
        'action_type': 'login',
        'location': 'US-TX',
        'asset_accessed': 'workstation_001',
        'data_category': 'public'
    }
    result = analyzer.analyze_activity('john_smith', normal_activity)
    print(f"Risk Score: {result.risk_score:.1f} | Category: {result.behavior_category}")
    
    # Test suspicious activity - unusual location
    print("\n[TEST 2] Suspicious activity - unusual location (China)...")
    suspicious_activity = {
        'timestamp': '2025-01-20T23:45:00',
        'action_type': 'data_access',
        'location': 'CN-Beijing',
        'asset_accessed': 'database_prod',
        'data_category': 'financial',
        'vpn_used': True,
        'vpn_location': 'CN'
    }
    result = analyzer.analyze_activity('john_smith', suspicious_activity)
    print(f"Risk Score: {result.risk_score:.1f} | Category: {result.behavior_category}")
    print(f"Recommendation: {result.recommendation}")
    
    # Test insider threat - data exfiltration
    print("\n[TEST 3] Insider threat - large data transfer...")
    threat_activity = {
        'timestamp': '2025-01-20T22:00:00',
        'action_type': 'data_exfiltration',
        'location': 'US-TX',
        'asset_accessed': 'network_drive',
        'data_category': 'trade_secret',
        'data_volume_mb': 5000,
        'destination_type': 'external'
    }
    result = analyzer.analyze_activity('john_smith', threat_activity)
    print(f"Risk Score: {result.risk_score:.1f} | Category: {result.behavior_category}")
    print(f"Recommendation: {result.recommendation}")
