#!/usr/bin/env python3
"""
Safety System Test & Demo
========================

Quick test to demonstrate the LMS safety control system.
"""

import os
import time
import subprocess
import sys

def run_command(cmd):
    """Run a command and return output"""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        return result.stdout.strip()
    except Exception as e:
        return f"Error: {e}"

def demo_safety_system():
    """Demonstrate the safety control features"""
    
    print("🛡️  DISTINCTIVE ANALYTICS LMS SAFETY SYSTEM DEMO")
    print("="*50)
    
    # Show current status
    print("\n1️⃣  Checking current status...")
    os.system("python maintenance_mode.py status")
    
    input("\nPress Enter to continue...")
    
    # Enable maintenance mode
    print("\n2️⃣  Enabling maintenance mode...")
    os.system('python maintenance_mode.py enable "Demo test"')
    
    input("\nPress Enter to continue...")
    
    # Show status during maintenance
    print("\n3️⃣  Status during maintenance...")
    os.system("python maintenance_mode.py status")
    
    input("\nPress Enter to continue...")
    
    # Disable maintenance mode
    print("\n4️⃣  Disabling maintenance mode...")
    os.system("python maintenance_mode.py disable")
    
    input("\nPress Enter to continue...")
    
    # Final status check
    print("\n5️⃣  Final status check...")
    os.system("python maintenance_mode.py status")
    
    print("\n✅ Demo complete!")
    print("\nSafety commands available:")
    print("  python maintenance_mode.py enable [reason]   # Regular maintenance")
    print("  python maintenance_mode.py emergency [reason] # Emergency shutdown")  
    print("  python maintenance_mode.py disable           # Re-enable LMS")
    print("  python maintenance_mode.py status            # Check status")

if __name__ == "__main__":
    demo_safety_system()