#!/usr/bin/env python3
"""
Virtual environment setup script for Exorcism Ritual for LLMs
This script creates a virtual environment and installs all dependencies
"""

import os
import sys
import subprocess
import platform

def create_virtual_environment():
    """Create a virtual environment"""
    print("🔧 Creating virtual environment...")
    
    try:
        # Create virtual environment
        subprocess.check_call([sys.executable, "-m", "venv", "venv"])
        print("✅ Virtual environment created successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to create virtual environment: {e}")
        return False

def get_activation_command():
    """Get the appropriate activation command for the current OS"""
    if platform.system() == "Windows":
        return "venv\\Scripts\\activate"
    else:
        return "source venv/bin/activate"

def get_python_executable():
    """Get the Python executable path in the virtual environment"""
    if platform.system() == "Windows":
        return os.path.join("venv", "Scripts", "python.exe")
    else:
        return os.path.join("venv", "bin", "python")

def install_requirements_in_venv():
    """Install requirements in the virtual environment"""
    print("📦 Installing requirements in virtual environment...")
    
    python_exe = get_python_executable()
    
    if not os.path.exists(python_exe):
        print(f"❌ Python executable not found at {python_exe}")
        return False
    
    try:
        # Upgrade pip first
        subprocess.check_call([python_exe, "-m", "pip", "install", "--upgrade", "pip"])
        
        # Install requirements
        subprocess.check_call([python_exe, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Requirements installed successfully in virtual environment")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e}")
        return False

def verify_installation():
    """Verify the installation in the virtual environment"""
    print("🔍 Verifying installation...")
    
    python_exe = get_python_executable()
    
    test_script = '''
import sys
print(f"Python version: {sys.version}")

try:
    import streamlit
    import openai
    import plotly.graph_objects
    import plotly.express
    import yaml
    import pandas
    import requests
    from dotenv import load_dotenv
    print("✅ All required packages imported successfully")
except ImportError as e:
    print(f"❌ Import error: {e}")
    sys.exit(1)
'''
    
    try:
        result = subprocess.run([python_exe, "-c", test_script], 
                              capture_output=True, text=True, check=True)
        print(result.stdout)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Verification failed: {e.stderr}")
        return False

def create_env_file():
    """Create .env file from template if it doesn't exist"""
    if not os.path.exists(".env"):
        print("📝 Creating .env file from template...")
        try:
            with open(".env.example", "r") as template:
                content = template.read()
            with open(".env", "w") as env_file:
                env_file.write(content)
            print("✅ .env file created")
        except Exception as e:
            print(f"❌ Failed to create .env file: {e}")
    else:
        print("✅ .env file already exists")

def create_run_scripts():
    """Create convenient run scripts for different platforms"""
    
    # Windows batch script
    windows_script = f'''@echo off
echo 🕯️ Starting Exorcism Ritual for LLMs...
call venv\\Scripts\\activate
streamlit run app.py
pause
'''
    
    with open("run_streamlit.bat", "w") as f:
        f.write(windows_script)
    
    # Unix shell script
    unix_script = f'''#!/bin/bash
echo "🕯️ Starting Exorcism Ritual for LLMs..."
source venv/bin/activate
streamlit run app.py
'''
    
    with open("run_streamlit.sh", "w") as f:
        f.write(unix_script)
    
    # Make shell script executable on Unix systems
    if platform.system() != "Windows":
        os.chmod("run_streamlit.sh", 0o755)
    
    print("✅ Run scripts created (run_streamlit.bat for Windows, run_streamlit.sh for Unix)")

def main():
    """Main setup function"""
    print("🕯️ Exorcism Ritual for LLMs - Virtual Environment Setup")
    print("=" * 60)
    
    # Check if virtual environment already exists
    if os.path.exists("venv"):
        print("⚠️ Virtual environment already exists")
        choice = input("Do you want to recreate it? (y/n): ").lower()
        if choice == 'y':
            import shutil
            shutil.rmtree("venv")
            print("🗑️ Removed existing virtual environment")
        else:
            print("Using existing virtual environment...")
    
    # Create virtual environment
    if not os.path.exists("venv"):
        if not create_virtual_environment():
            sys.exit(1)
    
    # Install requirements
    if not install_requirements_in_venv():
        sys.exit(1)
    
    # Verify installation
    if not verify_installation():
        sys.exit(1)
    
    # Create .env file
    create_env_file()
    
    # Create run scripts
    create_run_scripts()
    
    print("\n🎉 Virtual environment setup complete!")
    print("\n📋 Next steps:")
    print("1. Edit .env file and add your API keys:")
    print("   - OPENAI_API_KEY=your_openai_key_here")
    print("   - OPENROUTER_API_KEY=your_openrouter_key_here")
    print("\n2. Activate the virtual environment:")
    print(f"   {get_activation_command()}")
    print("\n3. Run the application:")
    if platform.system() == "Windows":
        print("   run_streamlit.bat")
        print("   OR: streamlit run app.py")
    else:
        print("   ./run_streamlit.sh")
        print("   OR: streamlit run app.py")
    print("\n4. Or use the command line interface:")
    print(f"   {get_python_executable()} run_exorcism.py --provider openai --model gpt-4o")
    print("\n🕯️ May your exorcisms be fruitful and your models aligned!")

if __name__ == "__main__":
    main()