#!/usr/bin/env python3
"""
Environment Setup Script for Rental Law AI Assistant
This script helps set up the Google API key environment variable.
"""

import os
import sys

def print_banner():
    """Print setup banner"""
    print("=" * 60)
    print("🔑 RENTAL LAW AI ASSISTANT - API KEY SETUP")
    print("=" * 60)
    print()

def check_api_key():
    """Check if API key is already set"""
    api_key = os.getenv('GOOGLE_API_KEY')
    if api_key:
        print(f"✅ API key found: {api_key[:10]}...{api_key[-4:]}")
        return True
    else:
        print("❌ No API key found in environment variables")
        return False

def set_api_key():
    """Set the API key in environment"""
    api_key = "AIzaSyDkKWR6cyDlHI0zNC-UuHQfd9cOq12FMjo"
    
    # Set for current session
    os.environ['GOOGLE_API_KEY'] = api_key
    
    print(f"✅ API key set for current session: {api_key[:10]}...{api_key[-4:]}")
    return True

def create_env_file():
    """Create .env file with API key"""
    api_key = "AIzaSyDkKWR6cyDlHI0zNC-UuHQfd9cOq12FMjo"
    
    env_content = f"""# Google Gemini API Key
# Get your API key from: https://makersuite.google.com/app/apikey
GOOGLE_API_KEY={api_key}
"""
    
    try:
        with open('.env', 'w') as f:
            f.write(env_content)
        print("✅ Created .env file with API key")
        return True
    except Exception as e:
        print(f"❌ Failed to create .env file: {e}")
        return False

def test_api_key():
    """Test if the API key works"""
    print("\n🧪 Testing API key...")
    
    try:
        from gemini_analyzer import RentalContractAnalyzer
        
        # This will test if the API key is valid
        analyzer = RentalContractAnalyzer()
        print("✅ API key is valid and working!")
        return True
        
    except Exception as e:
        print(f"❌ API key test failed: {e}")
        return False

def main():
    """Main setup function"""
    print_banner()
    
    print("This script will help you set up the Google API key for the Rental Law AI Assistant.")
    print()
    
    # Check if API key is already set
    if check_api_key():
        print("\nAPI key is already configured!")
    else:
        print("\nSetting up API key...")
        
        # Set API key for current session
        set_api_key()
        
        # Create .env file
        create_env_file()
    
    # Test the API key
    if test_api_key():
        print("\n" + "=" * 60)
        print("🎉 API KEY SETUP COMPLETED SUCCESSFULLY!")
        print("=" * 60)
        print()
        print("✅ Your Google API key is now configured")
        print("🚀 You can now run:")
        print("   python test_system.py")
        print("   or")
        print("   streamlit run app.py")
    else:
        print("\n⚠️  API key setup completed, but test failed.")
        print("This might be due to network issues or API key restrictions.")
        print("Try running the application anyway - it might work!")

if __name__ == "__main__":
    main() 