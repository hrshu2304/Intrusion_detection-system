"""
Quick Setup Script for Network IDS
Run this to install required dependencies
"""

import subprocess
import sys
import platform

def install_scapy():
    """Install Scapy library"""
    print("Installing Scapy...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "scapy"])
        print("✓ Scapy installed successfully!")
        return True
    except subprocess.CalledProcessError:
        print("✗ Failed to install Scapy")
        print("Try manual install: pip install scapy")
        return False

def main():
    print("=" * 60)
    print("Network IDS - Setup Script")
    print("=" * 60)
    
    # Check Python version
    print(f"\nPython Version: {sys.version}")
    print(f"Operating System: {platform.system()}")
    
    # Install Scapy
    print("\n" + "-" * 60)
    if install_scapy():
        print("\n" + "=" * 60)
        print("Setup Complete!")
        print("=" * 60)
        print("\nTo run the IDS:")
        print("\nOn Windows (as Administrator):")
        print("  python ids_system.py")
        print("\nOn Linux/Mac (with sudo):")
        print("  sudo python3 ids_system.py")
        print("\nPress Ctrl+C to stop the IDS")
        print("Alerts will be saved to: ids_alerts.txt")
        print("=" * 60)
    else:
        print("\nPlease install Scapy manually and try again.")

if __name__ == "__main__":
    main()
