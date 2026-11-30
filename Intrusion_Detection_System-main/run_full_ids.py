"""
Run IDS Backend and Streamlit Frontend Together
This script helps manage both processes
"""

import subprocess
import sys
import os
import time

def main():
    print("=" * 70)
    print("Network IDS - Backend + Frontend Launcher")
    print("=" * 70)
    
    # Install Streamlit if not present
    print("\n[1/3] Checking dependencies...")
    try:
        import streamlit
        print("✓ Streamlit is installed")
    except ImportError:
        print("Installing Streamlit...")
        subprocess.check_call([sys.executable, "-m", "pip", "install", "streamlit", "plotly", "pandas"])
        print("✓ Streamlit installed")
    
    print("\n" + "=" * 70)
    print("[2/3] Starting IDS Backend (Packet Capture)")
    print("=" * 70)
    print("Note: Backend runs in background")
    print("Dashboard will open at: http://localhost:8501\n")
    
    # Start IDS backend in background
    ids_process = subprocess.Popen(
        [sys.executable, "ids_system.py"],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE
    )
    
    print("[✓] IDS Backend started (PID: {})".format(ids_process.pid))
    
    # Give backend time to start
    time.sleep(2)
    
    print("\n" + "=" * 70)
    print("[3/3] Starting Streamlit Frontend")
    print("=" * 70)
    print("Opening browser to http://localhost:8501...\n")
    
    # Start Streamlit frontend
    try:
        subprocess.run(
            [sys.executable, "-m", "streamlit", "run", "ids_frontend.py"],
            check=False
        )
    except KeyboardInterrupt:
        print("\n[!] Shutting down...")
    finally:
        # Terminate backend process
        ids_process.terminate()
        try:
            ids_process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            ids_process.kill()
        
        print("✓ IDS Backend stopped")
        print("✓ Streamlit Frontend stopped")
        print("\n" + "=" * 70)
        print("All processes stopped. Goodbye!")
        print("=" * 70)

if __name__ == "__main__":
    main()
