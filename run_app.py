#!/usr/bin/env python3
"""
Task Tackler - Application Launcher
Choose which version to run: PWA, Streamlit, or Backend API
"""

import subprocess
import sys
import webbrowser
import time
import os
from pathlib import Path

def print_banner():
    """Print application banner"""
    print("""
    ╔══════════════════════════════════════════════════════════════╗
    ║                    🎯 Task Tackler v2.0                      ║
    ║                Bright days, focused nights ✨                ║
    ╚══════════════════════════════════════════════════════════════╝
    """)

def check_dependencies():
    """Check if required dependencies are installed"""
    try:
        import streamlit
        import fastapi
        import pandas
        import plotly
        return True
    except ImportError:
        print("❌ Missing dependencies. Please run: pip install -r requirements.txt")
        return False

def run_pwa():
    """Run the Progressive Web App"""
    print("🌐 Starting Task Tackler PWA...")
    print("📱 Opening in your default browser...")
    
    # Get the absolute path to index.html
    current_dir = Path(__file__).parent
    index_path = current_dir / "index.html"
    
    if index_path.exists():
        webbrowser.open(f"file://{index_path.absolute()}")
        print("✅ PWA opened in browser!")
        print("💡 Tip: You can install this as a PWA from your browser menu")
    else:
        print("❌ index.html not found!")

def run_streamlit():
    """Run the Streamlit application"""
    print("🚀 Starting Streamlit application...")
    print("📊 Opening at http://localhost:8501")
    
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", "streamlit_app.py"], check=True)
    except subprocess.CalledProcessError:
        print("❌ Failed to start Streamlit. Make sure it's installed.")
    except KeyboardInterrupt:
        print("\n👋 Streamlit app stopped.")

def run_backend():
    """Run the FastAPI backend"""
    print("🔧 Starting FastAPI backend...")
    print("📡 API will be available at http://localhost:8000")
    print("📚 API docs at http://localhost:8000/docs")
    
    try:
        subprocess.run([sys.executable, "backend.py"], check=True)
    except subprocess.CalledProcessError:
        print("❌ Failed to start backend. Make sure FastAPI is installed.")
    except KeyboardInterrupt:
        print("\n👋 Backend stopped.")

def run_all():
    """Run both Streamlit and Backend simultaneously"""
    print("🚀 Starting both Streamlit and Backend...")
    print("📊 Streamlit: http://localhost:8501")
    print("📡 Backend API: http://localhost:8000")
    
    try:
        # Start backend in background
        backend_process = subprocess.Popen([sys.executable, "backend.py"])
        time.sleep(2)  # Give backend time to start
        
        # Start Streamlit
        subprocess.run([sys.executable, "-m", "streamlit", "run", "streamlit_app.py"], check=True)
        
    except subprocess.CalledProcessError:
        print("❌ Failed to start applications.")
    except KeyboardInterrupt:
        print("\n👋 Stopping all applications...")
        backend_process.terminate()

def show_menu():
    """Display the main menu"""
    print("\n" + "="*60)
    print("Choose which version to run:")
    print("="*60)
    print("1. 🌐 Progressive Web App (PWA) - Browser-based")
    print("2. 📊 Streamlit App - Interactive Python web app")
    print("3. 🔧 Backend API - FastAPI REST API")
    print("4. 🚀 Run All - Streamlit + Backend together")
    print("5. ❌ Exit")
    print("="*60)

def main():
    """Main application launcher"""
    print_banner()
    
    # Check if we're in the right directory
    if not Path("index.html").exists():
        print("❌ Please run this script from the Task-Tackler2 directory")
        return
    
    while True:
        show_menu()
        
        try:
            choice = input("\nEnter your choice (1-5): ").strip()
            
            if choice == "1":
                run_pwa()
                break
            elif choice == "2":
                if check_dependencies():
                    run_streamlit()
                break
            elif choice == "3":
                if check_dependencies():
                    run_backend()
                break
            elif choice == "4":
                if check_dependencies():
                    run_all()
                break
            elif choice == "5":
                print("👋 Goodbye!")
                break
            else:
                print("❌ Invalid choice. Please enter 1-5.")
                
        except KeyboardInterrupt:
            print("\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"❌ An error occurred: {e}")

if __name__ == "__main__":
    main()
