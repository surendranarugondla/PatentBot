import subprocess
import time
import webbrowser
import sys
import os
import threading
import requests

def wait_for_backend():
    """Wait for backend to be ready"""
    for _ in range(30):  # Wait up to 30 seconds
        try:
            response = requests.get("http://localhost:5000/api/health", timeout=1)
            if response.status_code == 200:
                print("✅ Backend is ready!")
                return True
        except:
            pass
        time.sleep(1)
    return False

def wait_for_frontend():
    """Wait for frontend to be ready"""
    for _ in range(30):  # Wait up to 30 seconds
        try:
            response = requests.get("http://localhost:8501", timeout=1)
            if response.status_code == 200:
                print("✅ Frontend is ready!")
                return True
        except:
            pass
        time.sleep(1)
    return False

def run_app():
    print("🚀 Starting Patent Bot...")
    
    # Start backend
    print("📡 Starting backend server...")
    backend_process = subprocess.Popen([
        sys.executable, "backend.py"
    ], cwd=os.getcwd(), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    
    # Wait for backend to be ready
    if not wait_for_backend():
        print("❌ Backend failed to start")
        return
    
    # Start frontend with minimal output
    print("🎨 Starting frontend...")
    try:
        frontend_process = subprocess.Popen([
            sys.executable, "-m", "streamlit", "run", "frontend.py", 
            "--server.port=8501", "--logger.level=error"
        ], cwd=os.getcwd(), stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        
        # Wait for frontend to be ready
        if not wait_for_frontend():
            print("❌ Frontend failed to start")
            return
        
        # Open browser
        print("🌐 Opening browser...")
        webbrowser.open("http://localhost:8501")
        print("✨ Patent Bot is ready! Access at http://localhost:8501")
        
        try:
            # Keep both processes running
            backend_process.wait()
            frontend_process.wait()
        except KeyboardInterrupt:
            print("\n🛑 Shutting down...")
            backend_process.terminate()
            frontend_process.terminate()
            print("👋 Goodbye!")
            
    except Exception as e:
        print(f"❌ Error starting frontend: {e}")
        backend_process.terminate()

if __name__ == "__main__":
    run_app()