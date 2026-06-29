#!/usr/bin/env python3
"""
AI-SOC Backend Startup Wrapper
Simple script to start the backend server
"""

import sys
import os

# Add paths
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'backend'))

# Import and run
if __name__ == "__main__":
    from backend.app.main import app, logger
    import uvicorn
    
    logger.info("🚀 Starting AI-SOC Backend on http://localhost:8000")
    logger.info("📚 API Documentation: http://localhost:8000/docs")
    
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=False, access_log=False)
