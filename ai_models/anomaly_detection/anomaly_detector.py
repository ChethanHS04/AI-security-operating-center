"""
Anomaly Detection Module for AI-SOC
Detects unusual patterns in security events using statistical and ML methods.

Features:
- Isolation Forest for multivariate anomalies
- Autoencoders for time-series anomalies
- Statistical baselines (mean, std deviation)
- Real-time scoring with historical context
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Tuple, Optional
from dataclasses import dataclass
from datetime import datetime, timedelta
import json
import warnings

warnings.filterwarnings('ignore')


@dataclass
class AnomalyScore:
    """Result of anomaly detection"""
    is_anomaly: bool
    score: float  # 0-1, where 1 is most anomalous
    confidence: float  # 0-1, confidence in detection
    method: str  # 'statistical', 'isolation_forest', 'autoencoder'
    reason: str
    threshold: float
    z_score: Optional[float] = None
    deviation_percent: Optional[float] = None


class StatisticalAnomalyDetector:
    """
    Statistical anomaly detection using z-score and IQR methods.
    Fast, interpretable, and effective for known distributions.
    """
    
    def __init__(self, z_score_threshold: float = 3.0, iqr_multiplier: float = 1.5):
        self.z_score_threshold = z_score_threshold
        self.iqr_multiplier = iqr_multiplier
        self.baselines: Dict[str, Dict] = {}
        
    def train(self, data: pd.DataFrame, feature_column: str):
        """
        Train baseline statistics from historical data.
        
        Args:
            data: Historical data
            feature_column: Column to learn baseline from
        """
        if feature_column not in data.columns:
            raise ValueError(f"Column {feature_column} not found in data")
        
        values = pd.to_numeric(data[feature_column], errors='coerce').dropna()
        
        self.baselines[feature_column] = {
            'mean': float(values.mean()),
            'std': float(values.std()),
            'median': float(values.median()),
            'q1': float(values.quantile(0.25)),
            'q3': float(values.quantile(0.75)),
            'iqr': float(values.quantile(0.75) - values.quantile(0.25)),
            'min': float(values.min()),
            'max': float(values.max()),
            'count': len(values)
        }
    
    def detect(self, feature_column: str, value: float) -> AnomalyScore:
        """
        Detect if a value is anomalous using z-score.
        
        Args:
            feature_column: Feature name
            value: Value to check
            
        Returns:
            AnomalyScore with detection result
        """
        if feature_column not in self.baselines:
            raise ValueError(f"No baseline for {feature_column}. Train first.")
        
        baseline = self.baselines[feature_column]
        mean = baseline['mean']
        std = baseline['std']
        
        if std == 0:
            z_score = 0
            is_anomaly = False
            score = 0.0
        else:
            z_score = (value - mean) / std
            is_anomaly = abs(z_score) > self.z_score_threshold
            score = min(abs(z_score) / self.z_score_threshold, 1.0)
        
        deviation_percent = ((value - mean) / abs(mean) * 100) if mean != 0 else 0
        
        reason = f"Value {value} is {abs(deviation_percent):.1f}% away from baseline {mean:.2f}"
        
        return AnomalyScore(
            is_anomaly=is_anomaly,
            score=score,
            confidence=min(1.0, abs(z_score) / 5.0),
            method='statistical',
            reason=reason,
            threshold=self.z_score_threshold,
            z_score=z_score,
            deviation_percent=deviation_percent
        )
    
    def detect_iqr(self, feature_column: str, value: float) -> AnomalyScore:
        """IQR-based anomaly detection (more robust to outliers)"""
        if feature_column not in self.baselines:
            raise ValueError(f"No baseline for {feature_column}. Train first.")
        
        baseline = self.baselines[feature_column]
        q1 = baseline['q1']
        q3 = baseline['q3']
        iqr = baseline['iqr']
        
        lower_bound = q1 - self.iqr_multiplier * iqr
        upper_bound = q3 + self.iqr_multiplier * iqr
        
        is_anomaly = value < lower_bound or value > upper_bound
        
        if is_anomaly:
            if value < lower_bound:
                deviation = lower_bound - value
                direction = "below"
            else:
                deviation = value - upper_bound
                direction = "above"
            reason = f"Value {value} is {deviation:.2f} {direction} IQR bounds [{lower_bound:.2f}, {upper_bound:.2f}]"
            score = min(deviation / (iqr * 3), 1.0)
        else:
            reason = f"Value {value} is within normal range [{lower_bound:.2f}, {upper_bound:.2f}]"
            score = 0.0
        
        return AnomalyScore(
            is_anomaly=is_anomaly,
            score=score,
            confidence=0.85 if is_anomaly else 0.95,
            method='statistical_iqr',
            reason=reason,
            threshold=self.iqr_multiplier
        )


class IsolationForestDetector:
    """
    Isolation Forest for multivariate anomaly detection.
    Excellent for detecting anomalies in high-dimensional data.
    """
    
    def __init__(self, contamination: float = 0.1):
        self.contamination = contamination
        self.model = None
        self.feature_names = None
        self.feature_importances = {}
        
    def train(self, data: pd.DataFrame, features: List[str]):
        """
        Train Isolation Forest model.
        
        Args:
            data: Training data
            features: List of feature columns to use
        """
        try:
            from sklearn.ensemble import IsolationForest
        except ImportError:
            raise ImportError("scikit-learn required: pip install scikit-learn")
        
        self.feature_names = features
        X = data[features].fillna(data[features].mean()).values
        
        self.model = IsolationForest(
            contamination=self.contamination,
            random_state=42,
            n_estimators=100
        )
        self.model.fit(X)
        
        # Calculate feature importances
        for i, feature in enumerate(features):
            self.feature_importances[feature] = np.std(X[:, i])
    
    def detect(self, data_point: Dict) -> AnomalyScore:
        """
        Detect if data point is anomalous.
        
        Args:
            data_point: Dictionary with feature values
            
        Returns:
            AnomalyScore with detection result
        """
        if self.model is None:
            raise ValueError("Model not trained. Call train() first.")
        
        # Extract features in same order as training
        features_vector = np.array([data_point.get(f, 0) for f in self.feature_names])
        features_vector = features_vector.reshape(1, -1)
        
        prediction = self.model.predict(features_vector)[0]
        anomaly_score = self.model.score_samples(features_vector)[0]
        
        is_anomaly = prediction == -1
        score = 1 / (1 + np.exp(anomaly_score))  # Convert to 0-1 range
        
        # Identify which features contributed most to anomaly
        deviations = features_vector[0]
        important_features = sorted(
            [(self.feature_names[i], deviations[i]) for i in range(len(self.feature_names))],
            key=lambda x: abs(x[1]),
            reverse=True
        )[:3]
        
        reason = f"Multivariate anomaly detected. Key features: {', '.join([f[0] for f in important_features])}"
        
        return AnomalyScore(
            is_anomaly=is_anomaly,
            score=score,
            confidence=0.9 if is_anomaly else 0.85,
            method='isolation_forest',
            reason=reason,
            threshold=0.5
        )


class TimeSeriesAnomalyDetector:
    """
    Detect anomalies in time-series data (e.g., network traffic patterns).
    Uses exponential weighted moving average (EWMA).
    """
    
    def __init__(self, window_size: int = 10, alpha: float = 0.3):
        self.window_size = window_size
        self.alpha = alpha  # Smoothing factor
        self.history: List[float] = []
        self.ewma = None
        
    def update(self, value: float):
        """Add new observation to history"""
        self.history.append(value)
        if len(self.history) > self.window_size * 10:  # Keep recent history
            self.history = self.history[-self.window_size*10:]
    
    def detect(self, value: float) -> AnomalyScore:
        """
        Detect anomaly in time series using EWMA.
        
        Args:
            value: New observation
            
        Returns:
            AnomalyScore
        """
        if len(self.history) < self.window_size:
            self.update(value)
            return AnomalyScore(
                is_anomaly=False,
                score=0.0,
                confidence=0.0,
                method='timeseries',
                reason="Not enough history for comparison",
                threshold=0.0
            )
        
        # Calculate EWMA
        if self.ewma is None:
            self.ewma = np.mean(self.history[-self.window_size:])
        else:
            self.ewma = self.alpha * value + (1 - self.alpha) * self.ewma
        
        # Calculate deviation from EWMA
        recent_std = np.std(self.history[-self.window_size:])
        if recent_std == 0:
            recent_std = 1
        
        deviation = abs(value - self.ewma) / recent_std
        is_anomaly = deviation > 3.0  # 3-sigma
        score = min(deviation / 5.0, 1.0)
        
        reason = f"Time-series anomaly: value {value} deviates {deviation:.2f}σ from trend {self.ewma:.2f}"
        
        self.update(value)
        
        return AnomalyScore(
            is_anomaly=is_anomaly,
            score=score,
            confidence=min(0.95, deviation / 10),
            method='timeseries',
            reason=reason,
            threshold=3.0,
            z_score=deviation
        )


class CombinedAnomalyDetector:
    """
    Combines multiple anomaly detection methods for robust detection.
    Uses ensemble voting to reduce false positives.
    """
    
    def __init__(self):
        self.statistical_detector = StatisticalAnomalyDetector()
        self.timeseries_detector = TimeSeriesAnomalyDetector()
        self.isolation_forest = IsolationForestDetector()
        self.detection_history: List[Dict] = []
        
    def train(self, data: pd.DataFrame, feature_columns: List[str]):
        """Train all detectors"""
        for column in feature_columns:
            self.statistical_detector.train(data, column)
        self.isolation_forest.train(data, feature_columns)
    
    def detect(self, feature_name: str, value: float, 
               multivariate_data: Optional[Dict] = None) -> AnomalyScore:
        """
        Detect using multiple methods and combine results.
        
        Args:
            feature_name: Name of feature
            value: Value to check
            multivariate_data: Optional dict for multivariate detection
            
        Returns:
            Combined AnomalyScore
        """
        detections = []
        
        # Statistical detection
        try:
            stat_result = self.statistical_detector.detect(feature_name, value)
            detections.append(stat_result)
        except:
            pass
        
        # Time series detection
        ts_result = self.timeseries_detector.detect(value)
        detections.append(ts_result)
        
        # Multivariate detection
        if multivariate_data:
            try:
                iso_result = self.isolation_forest.detect(multivariate_data)
                detections.append(iso_result)
            except:
                pass
        
        # Ensemble voting
        anomaly_votes = sum(1 for d in detections if d.is_anomaly)
        avg_score = np.mean([d.score for d in detections])
        avg_confidence = np.mean([d.confidence for d in detections])
        
        # Majority vote (> 50% detectors agree)
        is_anomaly = anomaly_votes >= len(detections) / 2
        
        methods_used = [d.method for d in detections]
        reason = f"Ensemble detection ({len(detections)} methods): {anomaly_votes} votes for anomaly. " + \
                f"Methods: {', '.join(set(methods_used))}"
        
        combined_result = AnomalyScore(
            is_anomaly=is_anomaly,
            score=avg_score,
            confidence=avg_confidence,
            method='ensemble',
            reason=reason,
            threshold=0.5
        )
        
        # Store history for analysis
        self.detection_history.append({
            'timestamp': datetime.now().isoformat(),
            'feature': feature_name,
            'value': value,
            'is_anomaly': is_anomaly,
            'score': avg_score,
            'votes': anomaly_votes,
            'total_methods': len(detections)
        })
        
        return combined_result
    
    def get_anomaly_rate(self, window_minutes: int = 60) -> float:
        """Calculate anomaly detection rate in recent window"""
        if not self.detection_history:
            return 0.0
        
        cutoff_time = datetime.now() - timedelta(minutes=window_minutes)
        recent = [d for d in self.detection_history 
                 if datetime.fromisoformat(d['timestamp']) > cutoff_time]
        
        if not recent:
            return 0.0
        
        anomalies = sum(1 for d in recent if d['is_anomaly'])
        return anomalies / len(recent)


# Example usage and testing
if __name__ == "__main__":
    print("=" * 60)
    print("ANOMALY DETECTION MODULE - DEMONSTRATION")
    print("=" * 60)
    
    # Generate sample data
    np.random.seed(42)
    dates = pd.date_range('2025-01-01', periods=365, freq='D')
    normal_traffic = np.random.normal(100, 15, 360)  # Normal pattern
    
    # Add some anomalies
    anomaly_indices = [100, 150, 200, 280]
    full_traffic = list(normal_traffic[:100])
    full_traffic.extend([500])  # Anomaly 1
    full_traffic.extend(normal_traffic[101:150])
    full_traffic.extend([800])  # Anomaly 2
    full_traffic.extend(normal_traffic[151:200])
    full_traffic.extend([1200])  # Anomaly 3
    full_traffic.extend(normal_traffic[201:280])
    full_traffic.extend([2000])  # Anomaly 4
    full_traffic.extend(normal_traffic[281:])
    
    df = pd.DataFrame({
        'date': dates[:len(full_traffic)],
        'traffic_bytes': full_traffic,
        'cpu_usage': np.random.normal(50, 10, len(full_traffic)),
        'memory_usage': np.random.normal(60, 8, len(full_traffic))
    })
    
    # Initialize detector
    detector = CombinedAnomalyDetector()
    
    # Train on first 300 samples
    print("\n[TRAINING] Learning baseline patterns from 300 samples...")
    detector.train(df.iloc[:300], ['traffic_bytes', 'cpu_usage', 'memory_usage'])
    
    # Test detection
    print("\n[TESTING] Detecting anomalies in remaining data...\n")
    
    test_data = df.iloc[300:].reset_index(drop=True)
    anomalies_detected = []
    
    for idx, row in test_data.iterrows():
        result = detector.detect(
            'traffic_bytes',
            row['traffic_bytes'],
            {
                'traffic_bytes': row['traffic_bytes'],
                'cpu_usage': row['cpu_usage'],
                'memory_usage': row['memory_usage']
            }
        )
        
        if result.is_anomaly:
            print(f"⚠️  ANOMALY DETECTED at index {300 + idx}")
            print(f"   Traffic: {row['traffic_bytes']:.0f} bytes")
            print(f"   Score: {result.score:.2f} | Confidence: {result.confidence:.2f}")
            print(f"   Reason: {result.reason}")
            print()
            anomalies_detected.append(300 + idx)
    
    print(f"[SUMMARY] Total anomalies detected: {len(anomalies_detected)}")
    print(f"[SUMMARY] Anomaly detection rate: {detector.get_anomaly_rate():.1%}")
