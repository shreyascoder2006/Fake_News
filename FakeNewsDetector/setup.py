#!/usr/bin/env python3
"""
Setup script for the Fake News Detection application

This script helps set up the development environment and install dependencies.
"""

import subprocess
import sys
import os
from pathlib import Path

def run_command(command, cwd=None, shell=True):
    """Run a command and return the result"""
    try:
        result = subprocess.run(command, shell=shell, cwd=cwd, capture_output=True, text=True)
        if result.returncode != 0:
            print(f"❌ Error running command: {command}")
            print(f"Error: {result.stderr}")
            return False
        return True
    except Exception as e:
        print(f"❌ Exception running command: {command}")
        print(f"Exception: {e}")
        return False

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("ERROR: Python 3.8 or higher is required")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    print(f"Python version: {version.major}.{version.minor}.{version.micro}")
    return True

def check_node_version():
    """Check if Node.js is installed"""
    try:
        result = subprocess.run(["node", "--version"], capture_output=True, text=True)
        if result.returncode == 0:
            print(f"Node.js version: {result.stdout.strip()}")
            return True
    except FileNotFoundError:
        pass
    
    print("ERROR: Node.js is not installed or not in PATH")
    print("Please install Node.js 16+ from https://nodejs.org/")
    return False

def setup_backend():
    """Set up the backend environment"""
    print("\nSetting up backend...")
    
    backend_dir = Path("backend")
    if not backend_dir.exists():
        print("❌ Backend directory not found")
        return False
    
    # Install Python dependencies
    print("📦 Installing Python dependencies...")
    if not run_command("pip install -r requirements.txt", cwd=backend_dir):
        return False
    
    # Create necessary directories
    models_dir = backend_dir / "models"
    data_dir = backend_dir / "data"
    models_dir.mkdir(exist_ok=True)
    data_dir.mkdir(exist_ok=True)
    
    print("✅ Backend setup completed")
    return True

def setup_frontend():
    """Set up the frontend environment"""
    print("\n🔧 Setting up frontend...")
    
    frontend_dir = Path("frontend")
    if not frontend_dir.exists():
        print("❌ Frontend directory not found")
        return False
    
    # Install Node.js dependencies
    print("📦 Installing Node.js dependencies...")
    if not run_command("npm install", cwd=frontend_dir):
        return False
    
    print("✅ Frontend setup completed")
    return True

def create_sample_data():
    """Create sample data for testing"""
    print("\n📊 Creating sample data...")
    
    backend_dir = Path("backend")
    data_dir = backend_dir / "data"
    data_dir.mkdir(exist_ok=True)
    
    sample_data = [
        ("Scientists discover new species in the Amazon rainforest", 0),
        ("Breaking: Aliens land in New York City", 1),
        ("New study shows benefits of regular exercise", 0),
        ("Celebrity dies in mysterious circumstances", 1),
        ("Climate change affects global weather patterns", 0),
        ("Government covers up alien contact", 1),
        ("New technology improves renewable energy efficiency", 0),
        ("Vaccines cause autism, study claims", 1),
        ("Economic growth continues in developing countries", 0),
        ("Moon landing was faked by NASA", 1),
        ("Researchers find new treatment for cancer", 0),
        ("Secret society controls world governments", 1),
        ("Renewable energy costs continue to decrease", 0),
        ("5G towers cause coronavirus", 1),
        ("Global poverty rates decline significantly", 0),
    ]
    
    import pandas as pd
    df = pd.DataFrame(sample_data, columns=['text', 'label'])
    sample_path = data_dir / "sample_fake_news_dataset.csv"
    df.to_csv(sample_path, index=False)
    
    print(f"✅ Sample dataset created at {sample_path}")
    return True

def main():
    """Main setup function"""
    print("Fake News Detection App Setup")
    print("=" * 50)
    
    # Check system requirements
    if not check_python_version():
        return False
    
    if not check_node_version():
        return False
    
    # Set up backend
    if not setup_backend():
        print("❌ Backend setup failed")
        return False
    
    # Set up frontend
    if not setup_frontend():
        print("❌ Frontend setup failed")
        return False
    
    # Create sample data
    if not create_sample_data():
        print("❌ Sample data creation failed")
        return False
    
    print("\n🎉 Setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Install Tesseract OCR:")
    print("   - Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki")
    print("   - macOS: brew install tesseract")
    print("   - Linux: sudo apt-get install tesseract-ocr")
    print("\n2. Start the backend:")
    print("   cd backend && python run_server.py")
    print("\n3. Start the frontend (in a new terminal):")
    print("   cd frontend && npm start")
    print("\n4. Open your browser to http://localhost:3000")
    print("\n📚 For more information, see README.md")
    
    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
