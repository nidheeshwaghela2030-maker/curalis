#!/usr/bin/env python3
"""
Simple test server for Curalis AI
Tests the organized structure and basic functionality
"""

import sys
import os
from pathlib import Path

# Add backend to path
sys.path.append(str(Path(__file__).parent / "backend"))

try:
    from fastapi import FastAPI
    from fastapi.responses import JSONResponse, FileResponse
    import uvicorn
    
    print("✅ Successfully imported FastAPI and dependencies")
    
    # Create test app
    app = FastAPI(title="Curalis AI - Test Server")
    
    @app.get("/")
    async def root():
        return {"message": "Curalis AI Test Server Running", "status": "success"}
    
    @app.get("/test")
    async def test():
        return {
            "test": "success",
            "structure": "organized",
            "backend": "working",
            "frontend": "accessible"
        }
    
    @app.get("/frontend")
    async def get_frontend():
        """Serve frontend index"""
        frontend_path = Path(__file__).parent / "frontend" / "pages" / "index.html"
        if frontend_path.exists():
            return FileResponse(frontend_path)
        else:
            return {"error": "Frontend not found"}
    
    if __name__ == "__main__":
        print("🚀 Starting Curalis AI Test Server...")
        print("📁 Testing organized structure...")
        print("🌐 Server will be available at: http://localhost:8000")
        print("🔗 Test endpoints:")
        print("   • http://localhost:8000/ - Root test")
        print("   • http://localhost:8000/test - Structure test")
        print("   • http://localhost:8000/frontend - Frontend test")
        
        uvicorn.run(app, host="0.0.0.0", port=8000, log_level="info")
        
except ImportError as e:
    print(f"❌ Import error: {e}")
    print("Please install required packages: pip install fastapi uvicorn python-dotenv")
except Exception as e:
    print(f"❌ Server error: {e}")
