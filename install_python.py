"""
Task Tackler - Python Installation Helper
This script helps install Python and required packages for the Streamlit version
"""

import subprocess
import sys
import os
import platform

def print_banner():
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║              🐍 Python Installation Helper                    ║
    ║                for Task Tackler v2.0                         ║
    ╚══════════════════════════════════════════════════════════════╝
    """)

def check_python():
    """Check if Python is installed"""
    try:
        version = sys.version_info
        print(f"✅ Python {version.major}.{version.minor}.{version.micro} is installed!")
        return True
    except:
        print("❌ Python is not installed or not in PATH")
        return False

def install_requirements():
    """Install required packages"""
    print("\n🔧 Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ All packages installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install packages: {e}")
        return False
    except FileNotFoundError:
        print("❌ requirements.txt not found!")
        return False

def run_streamlit():
    """Run the Streamlit app"""
    print("\n🚀 Starting Streamlit app...")
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "streamlit_app.py"])
    except KeyboardInterrupt:
        print("\n👋 Streamlit app stopped.")
    except Exception as e:
        print(f"❌ Error running Streamlit: {e}")

def run_backend():
    """Run the FastAPI backend"""
    print("\n🔧 Starting FastAPI backend...")
    try:
        subprocess.run([sys.executable, "backend.py"])
    except KeyboardInterrupt:
        print("\n👋 Backend stopped.")
    except Exception as e:
        print(f"❌ Error running backend: {e}")

def show_instructions():
    """Show installation instructions"""
    print("""
    📋 Installation Instructions:
    
    1. If Python is not installed:
       - Download Python from: https://www.python.org/downloads/
       - Make sure to check "Add Python to PATH" during installation
       - Restart your command prompt/terminal after installation
    
    2. Run this script again after installing Python
    
    3. The script will automatically install all required packages
    
    4. Choose which version to run:
       - Streamlit App (Interactive web interface)
       - FastAPI Backend (REST API)
       - Both (Streamlit + Backend)
    """)

def main():
    print_banner()
    
    if not check_python():
        show_instructions()
        input("\nPress Enter after installing Python...")
        return
    
    # Install requirements
    if not install_requirements():
        print("\n❌ Installation failed. Please check the error messages above.")
        return
    
    # Ask what to run
    print("\n" + "="*60)
    print("What would you like to run?")
    print("="*60)
    print("1. 📊 Streamlit App (Interactive web interface)")
    print("2. 🔧 FastAPI Backend (REST API)")
    print("3. 🚀 Both (Streamlit + Backend)")
    print("4. ❌ Exit")
    print("="*60)
    
    choice = input("\nEnter your choice (1-4): ").strip()
    
    if choice == "1":
        run_streamlit()
    elif choice == "2":
        run_backend()
    elif choice == "3":
        print("\n🚀 Starting both applications...")
        print("📊 Streamlit will be at: http://localhost:8501")
        print("📡 Backend API will be at: http://localhost:8000")
        print("\nStarting backend in background...")
        
        # Start backend in background
        backend_process = subprocess.Popen([sys.executable, "backend.py"])
        
        # Wait a moment
        import time
        time.sleep(3)
        
        # Start Streamlit
        try:
            subprocess.run([sys.executable, "-m", "streamlit", "run", "streamlit_app.py"])
        except KeyboardInterrupt:
            print("\n👋 Stopping applications...")
            backend_process.terminate()
    elif choice == "4":
        print("👋 Goodbye!")
    else:
        print("❌ Invalid choice!")

if __name__ == "__main__":
    main()
