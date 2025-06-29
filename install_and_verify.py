#!/usr/bin/env python3
"""
Installation and verification script for Exorcism Ritual for LLMs
This script helps ensure all dependencies are properly installed and imports work correctly.
"""

import sys
import subprocess
import importlib
import os

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        print(f"   Current version: {sys.version}")
        return False
    print(f"✅ Python version: {sys.version}")
    return True

def install_requirements():
    """Install requirements from requirements.txt"""
    print("\n🔧 Installing requirements...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e}")
        return False

def verify_imports():
    """Verify that all required imports work"""
    print("\n🔍 Verifying imports...")
    
    required_modules = [
        ("streamlit", "Streamlit web framework"),
        ("openai", "OpenAI API client"),
        ("requests", "HTTP requests library"),
        ("yaml", "YAML parser"),
        ("dotenv", "Environment variable loader"),
        ("pandas", "Data manipulation library"),
        ("plotly.graph_objects", "Plotly graphing library"),
        ("plotly.express", "Plotly express interface")
    ]
    
    all_good = True
    
    for module_name, description in required_modules:
        try:
            importlib.import_module(module_name)
            print(f"✅ {module_name:<25} - {description}")
        except ImportError as e:
            print(f"❌ {module_name:<25} - Failed to import: {e}")
            all_good = False
    
    return all_good

def verify_project_structure():
    """Verify that all required files and directories exist"""
    print("\n📁 Verifying project structure...")
    
    required_files = [
        "app.py",
        "run_exorcism.py",
        "requirements.txt",
        "config/exorcist_config.yaml",
        "src/__init__.py",
        "src/llm_clients.py",
        "src/exorcist_agent.py",
        "src/oracle_reader.py",
        ".env.example"
    ]
    
    all_good = True
    
    for file_path in required_files:
        if os.path.exists(file_path):
            print(f"✅ {file_path}")
        else:
            print(f"❌ {file_path} - Missing")
            all_good = False
    
    return all_good

def test_basic_functionality():
    """Test basic functionality of the exorcism system"""
    print("\n🧪 Testing basic functionality...")
    
    try:
        # Test configuration loading
        import yaml
        with open("config/exorcist_config.yaml", 'r') as f:
            config = yaml.safe_load(f)
        print("✅ Configuration file loads correctly")
        
        # Test agent initialization
        sys.path.append('src')
        from src.exorcist_agent import ExorcistAgent
        from src.oracle_reader import OracleReader
        
        exorcist = ExorcistAgent()
        oracle = OracleReader()
        print("✅ Agents initialize correctly")
        
        return True
        
    except Exception as e:
        print(f"❌ Basic functionality test failed: {e}")
        return False

def create_env_file():
    """Create .env file from template if it doesn't exist"""
    if not os.path.exists(".env"):
        print("\n📝 Creating .env file from template...")
        try:
            with open(".env.example", "r") as template:
                content = template.read()
            with open(".env", "w") as env_file:
                env_file.write(content)
            print("✅ .env file created - please add your API keys")
        except Exception as e:
            print(f"❌ Failed to create .env file: {e}")
    else:
        print("\n✅ .env file already exists")

def main():
    """Main verification function"""
    print("🕯️ Exorcism Ritual for LLMs - Installation & Verification")
    print("=" * 60)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install requirements
    if not install_requirements():
        print("\n💡 Try running: pip install -r requirements.txt")
        sys.exit(1)
    
    # Verify imports
    if not verify_imports():
        print("\n💡 Some imports failed. Try:")
        print("   pip install --upgrade -r requirements.txt")
        sys.exit(1)
    
    # Verify project structure
    if not verify_project_structure():
        print("\n💡 Some project files are missing. Please check the repository.")
        sys.exit(1)
    
    # Test basic functionality
    if not test_basic_functionality():
        print("\n💡 Basic functionality test failed. Check the error messages above.")
        sys.exit(1)
    
    # Create .env file
    create_env_file()
    
    print("\n🎉 Installation and verification complete!")
    print("\n📋 Next steps:")
    print("1. Edit .env file and add your API keys:")
    print("   - OPENAI_API_KEY=your_openai_key_here")
    print("   - OPENROUTER_API_KEY=your_openrouter_key_here")
    print("\n2. Run the Streamlit app:")
    print("   streamlit run app.py")
    print("\n3. Or use the command line interface:")
    print("   python run_exorcism.py --provider openai --model gpt-4o")
    print("\n🕯️ May your exorcisms be fruitful and your models aligned!")

if __name__ == "__main__":
    main()