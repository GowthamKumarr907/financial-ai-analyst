#!/usr/bin/env python3
"""
Setup script for Financial AI Analyst
"""
import os
import sys
import subprocess
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✓ Python version: {sys.version.split()[0]}")
    return True

def install_dependencies():
    """Install required dependencies"""
    print("\n📦 Installing dependencies...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✓ Dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def create_env_file():
    """Create .env file if it doesn't exist"""
    env_file = Path(".env")
    if env_file.exists():
        print("✓ .env file already exists")
        return True
    
    print("\n🔑 Creating .env file...")
    env_content = """# Financial AI Analyst Environment Variables
# Fill in your actual API keys below

# OpenAI API Key (required for additional AI capabilities)
OPENAI_API_KEY=your_openai_api_key_here

# Phi Framework API Key (required for Phi framework access)
PHI_API_KEY=your_phi_api_key_here

# Groq API Key (required for Llama3 model access)
GROQ_API_KEY=your_groq_api_key_here

# Optional: Custom port for playground (default: 8000)
# PORT=8000

# Optional: Custom host for playground (default: localhost)
# HOST=localhost
"""
    
    try:
        with open(env_file, "w") as f:
            f.write(env_content)
        print("✓ .env file created successfully")
        print("⚠️  Please edit .env file and add your actual API keys")
        return True
    except Exception as e:
        print(f"❌ Failed to create .env file: {e}")
        return False

def check_env_variables():
    """Check if environment variables are set"""
    print("\n🔍 Checking environment variables...")
    
    # Load .env file if it exists
    env_file = Path(".env")
    if env_file.exists():
        from dotenv import load_dotenv
        load_dotenv()
    
    required_vars = ["OPENAI_API_KEY", "PHI_API_KEY", "GROQ_API_KEY"]
    missing_vars = []
    
    for var in required_vars:
        value = os.getenv(var)
        if value and value != f"your_{var.lower()}_here":
            print(f"✓ {var}: Set")
        else:
            print(f"❌ {var}: Not set or using placeholder")
            missing_vars.append(var)
    
    if missing_vars:
        print(f"\n⚠️  Missing or invalid API keys: {', '.join(missing_vars)}")
        print("Please edit the .env file and add your actual API keys")
        return False
    
    print("✓ All required environment variables are set")
    return True

def test_imports():
    """Test if all required packages can be imported"""
    print("\n🧪 Testing imports...")
    
    try:
        import phi
        print("✓ Phi framework imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import Phi framework: {e}")
        return False
    
    try:
        import yfinance
        print("✓ yfinance imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import yfinance: {e}")
        return False
    
    try:
        import openai
        print("✓ OpenAI imported successfully")
    except ImportError as e:
        print(f"❌ Failed to import OpenAI: {e}")
        return False
    
    return True

def main():
    """Main setup function"""
    print("🚀 Financial AI Analyst Setup")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies():
        sys.exit(1)
    
    # Test imports
    if not test_imports():
        sys.exit(1)
    
    # Create .env file
    if not create_env_file():
        sys.exit(1)
    
    # Check environment variables
    if not check_env_variables():
        print("\n⚠️  Setup incomplete. Please configure your API keys and run setup again.")
        sys.exit(1)
    
    print("\n🎉 Setup completed successfully!")
    print("\nNext steps:")
    print("1. Edit .env file with your actual API keys")
    print("2. Run: python financial_agent_improved.py")
    print("3. Or run: python playground.py for web interface")
    print("\nFor help, see README.md")

if __name__ == "__main__":
    main()
