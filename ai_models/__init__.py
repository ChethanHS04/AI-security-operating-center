"""
AI-SOC ML/AI Models Package
Complete ML/AI detection and analysis framework for Security Operations Center
"""

__version__ = "1.0.0"
__author__ = "AI-SOC Team"

from .backend_integration import MLModelManager, get_model_manager, register_ml_routes

__all__ = ['MLModelManager', 'get_model_manager', 'register_ml_routes']
