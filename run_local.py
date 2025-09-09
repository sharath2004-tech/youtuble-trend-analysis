#!/usr/bin/env python3
"""
Local runner script for the YouTube ML Analysis Platform
"""

import subprocess
import sys
import os
from config import Config

def check_dependencies():
    """Check if all required dependencies are installed"""
    try:
        import streamlit
        import pandas
        import numpy
        import sklearn
        import xgboost
        import plotly
        import firebase_admin
        print("✅ All dependencies are installed")
        return True
    except ImportError as e:
        print(f"❌ Missing dependency: {e}")
        print("Please run: pip install -r requirements.txt")
        return False

def check_environment():
    """Check environment variables and configuration"""
    warnings = Config.validate_config()
    
    if warnings:
        print("⚠️  Configuration warnings:")
        for warning in warnings:
            print(f"   - {warning}")
        print()
    
    # Check if .env file exists
    if not os.path.exists('.env'):
        print("⚠️  .env file not found. Copy .env.example to .env and configure your API keys.")
        print("   cp .env.example .env")
        print()

def main():
    """Main function to run the Streamlit app"""
    print("🚀 Starting YouTube ML Analysis Platform...")
    print("=" * 50)
    
    # Check dependencies
    if not check_dependencies():
        sys.exit(1)
    
    # Check environment
    check_environment()
    
    # Run Streamlit app
    try:
        print(f"🌐 Starting server on http://{Config.STREAMLIT_SERVER_ADDRESS}:{Config.STREAMLIT_SERVER_PORT}")
        print("📊 Loading YouTube ML Analysis Platform...")
        print("=" * 50)
        
        subprocess.run([
            sys.executable, "-m", "streamlit", "run", "app.py",
            "--server.port", str(Config.STREAMLIT_SERVER_PORT),
            "--server.address", Config.STREAMLIT_SERVER_ADDRESS,
            "--theme.primaryColor", "#667eea",
            "--theme.backgroundColor", "#ffffff",
            "--theme.secondaryBackgroundColor", "#f0f2f6"
        ])
        
    except KeyboardInterrupt:
        print("\n👋 Shutting down the application...")
    except Exception as e:
        print(f"❌ Error running the application: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()