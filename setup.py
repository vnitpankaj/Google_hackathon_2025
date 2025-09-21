#!/usr/bin/env python3
"""
Setup script for Rental Law AI Assistant
Automates the initial setup process including data collection and database building.
"""

import os
import sys
import subprocess
import time
from pathlib import Path

def print_banner():
    """Print setup banner"""
    print("=" * 60)
    print("🏠 RENTAL LAW AI ASSISTANT - SETUP")
    print("=" * 60)
    print()

def check_python_version():
    """Check if Python version is compatible"""
    print("🔍 Checking Python version...")
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python {sys.version.split()[0]} - Compatible")
    return True

def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def check_api_key():
    """Check if API key is configured"""
    print("\n🔑 Checking API key configuration...")
    
    # Check for .env file
    if os.path.exists(".env"):
        with open(".env", "r") as f:
            content = f.read()
            if "GOOGLE_API_KEY=" in content and "your_google_api_key_here" not in content:
                print("✅ API key found in .env file")
                return True
    
    # Check environment variable
    if os.getenv("GOOGLE_API_KEY"):
        print("✅ API key found in environment variable")
        return True
    
    print("⚠️  API key not found")
    print("Please set up your Google Gemini API key:")
    print("1. Get your API key from: https://makersuite.google.com/app/apikey")
    print("2. Create a .env file with: GOOGLE_API_KEY=your_key_here")
    print("3. Or set the GOOGLE_API_KEY environment variable")
    return False

def collect_data():
    """Collect rental law data"""
    print("\n📚 Collecting rental law data...")
    try:
        subprocess.check_call([sys.executable, "data_collector.py"])
        print("✅ Data collection completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Data collection failed: {e}")
        return False

def build_database():
    """Build the vector database"""
    print("\n🔍 Building vector database...")
    try:
        subprocess.check_call([sys.executable, "vector_database.py"])
        print("✅ Vector database built successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Database build failed: {e}")
        return False

def test_pipeline():
    """Test the RAG pipeline"""
    print("\n🧪 Testing RAG pipeline...")
    try:
        subprocess.check_call([sys.executable, "rag_pipeline.py"])
        print("✅ Pipeline test completed")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Pipeline test failed: {e}")
        return False

def main():
    """Main setup function"""
    print_banner()
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        print("\n❌ Setup failed at dependency installation")
        sys.exit(1)
    
    # Check API key
    if not check_api_key():
        print("\n⚠️  Please configure your API key and run setup again")
        print("You can still proceed with data collection and database building")
        response = input("Continue without API key? (y/N): ")
        if response.lower() != 'y':
            sys.exit(1)
    
    # Collect data
    if not collect_data():
        print("\n❌ Setup failed at data collection")
        sys.exit(1)
    
    # Build database
    if not build_database():
        print("\n❌ Setup failed at database building")
        sys.exit(1)
    
    # Test pipeline
    if not test_pipeline():
        print("\n⚠️  Pipeline test failed, but setup completed")
    
    print("\n" + "=" * 60)
    print("🎉 SETUP COMPLETED SUCCESSFULLY!")
    print("=" * 60)
    print()
    print("🚀 To start the application:")
    print("   streamlit run app.py")
    print()
    print("📖 For more information, see README.md")
    print("🔧 For troubleshooting, check the documentation")
    print()
    print("Happy analyzing! 🏠")

if __name__ == "__main__":
    main() 