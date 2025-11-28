#!/usr/bin/env python3
"""
Distinctive Analytics Safety Control System
==================================

This script provides emergency controls to enable/disable the entire LMS system.
Use this for maintenance, security incidents, or system updates.

Usage:
    python maintenance_mode.py enable    # Enable maintenance mode (disable LMS)
    python maintenance_mode.py disable   # Disable maintenance mode (enable LMS)
    python maintenance_mode.py status    # Check current status
    python maintenance_mode.py emergency # Emergency shutdown (creates lockfile)

Author: Distinctive Analytics Development Team
Created: November 2025
"""

import os
import sys
import json
import datetime
from pathlib import Path

# Configuration
MAINTENANCE_FILE = 'MAINTENANCE_MODE'
EMERGENCY_LOCKFILE = 'EMERGENCY_LOCK'
STATUS_FILE = 'maintenance_status.json'

class LMSSafetyControl:
    def __init__(self):
        self.base_dir = Path(__file__).parent
        self.maintenance_file = self.base_dir / MAINTENANCE_FILE
        self.emergency_file = self.base_dir / EMERGENCY_LOCKFILE
        self.status_file = self.base_dir / STATUS_FILE
        
    def enable_maintenance(self, reason="Manual maintenance"):
        """Enable maintenance mode"""
        maintenance_info = {
            'enabled': True,
            'reason': reason,
            'enabled_at': datetime.datetime.now().isoformat(),
            'enabled_by': os.getenv('USERNAME', 'system'),
            'type': 'maintenance'
        }
        
        # Create maintenance file
        with open(self.maintenance_file, 'w') as f:
            f.write(f"MAINTENANCE MODE ENABLED\n")
            f.write(f"Reason: {reason}\n")
            f.write(f"Time: {maintenance_info['enabled_at']}\n")
            f.write(f"By: {maintenance_info['enabled_by']}\n")
            
        # Update status file
        with open(self.status_file, 'w') as f:
            json.dump(maintenance_info, f, indent=2)
            
        print("🚫 MAINTENANCE MODE ENABLED")
        print(f"   Reason: {reason}")
        print(f"   Time: {maintenance_info['enabled_at']}")
        print("\n⚠️  LMS is now DISABLED for all users")
        print("   Use 'python maintenance_mode.py disable' to re-enable")
        
    def disable_maintenance(self):
        """Disable maintenance mode"""
        if not self.is_maintenance_enabled():
            print("✅ LMS is already ENABLED (maintenance mode not active)")
            return
            
        # Remove maintenance files
        if self.maintenance_file.exists():
            os.remove(self.maintenance_file)
        if self.emergency_file.exists():
            os.remove(self.emergency_file)
            
        # Update status
        status_info = {
            'enabled': False,
            'disabled_at': datetime.datetime.now().isoformat(),
            'disabled_by': os.getenv('USERNAME', 'system')
        }
        
        with open(self.status_file, 'w') as f:
            json.dump(status_info, f, indent=2)
            
        print("✅ MAINTENANCE MODE DISABLED")
        print(f"   Time: {status_info['disabled_at']}")
        print("\n🎉 LMS is now ENABLED for all users")
        
    def emergency_shutdown(self, reason="Emergency shutdown"):
        """Emergency shutdown with lockfile"""
        emergency_info = {
            'enabled': True,
            'reason': reason,
            'enabled_at': datetime.datetime.now().isoformat(),
            'enabled_by': os.getenv('USERNAME', 'system'),
            'type': 'emergency'
        }
        
        # Create both maintenance and emergency files
        with open(self.maintenance_file, 'w') as f:
            f.write(f"EMERGENCY SHUTDOWN ACTIVE\n")
            f.write(f"Reason: {reason}\n")
            f.write(f"Time: {emergency_info['enabled_at']}\n")
            f.write(f"By: {emergency_info['enabled_by']}\n")
            
        with open(self.emergency_file, 'w') as f:
            f.write(f"EMERGENCY LOCK ENGAGED\n")
            f.write(f"Contact system administrator\n")
            f.write(f"Time: {emergency_info['enabled_at']}\n")
            
        with open(self.status_file, 'w') as f:
            json.dump(emergency_info, f, indent=2)
            
        print("🚨 EMERGENCY SHUTDOWN ACTIVATED")
        print(f"   Reason: {reason}")
        print(f"   Time: {emergency_info['enabled_at']}")
        print("\n⛔ LMS is now LOCKED DOWN")
        print("   Emergency lock engaged - manual intervention required")
        
    def get_status(self):
        """Get current maintenance status"""
        if self.emergency_file.exists():
            return {
                'mode': 'emergency',
                'enabled': True,
                'message': 'Emergency shutdown active'
            }
        elif self.maintenance_file.exists():
            return {
                'mode': 'maintenance', 
                'enabled': True,
                'message': 'Maintenance mode enabled'
            }
        else:
            return {
                'mode': 'normal',
                'enabled': False,
                'message': 'LMS operational'
            }
            
    def is_maintenance_enabled(self):
        """Check if maintenance mode is enabled"""
        return self.maintenance_file.exists() or self.emergency_file.exists()
        
    def show_status(self):
        """Display current status"""
        status = self.get_status()
        
        print("\n" + "="*50)
        print("    DISTINCTIVE ANALYTICS LMS SAFETY STATUS")
        print("="*50)
        
        if status['enabled']:
            if status['mode'] == 'emergency':
                print("🚨 STATUS: EMERGENCY SHUTDOWN")
                print("⛔ LMS: LOCKED DOWN")
            else:
                print("🚫 STATUS: MAINTENANCE MODE")
                print("⚠️  LMS: DISABLED")
        else:
            print("✅ STATUS: OPERATIONAL")
            print("🎉 LMS: ENABLED")
            
        print(f"📝 MESSAGE: {status['message']}")
        
        # Show additional info if available
        if self.status_file.exists():
            try:
                with open(self.status_file, 'r') as f:
                    info = json.load(f)
                if 'enabled_at' in info:
                    print(f"⏰ SINCE: {info['enabled_at']}")
                if 'reason' in info:
                    print(f"🔍 REASON: {info['reason']}")
                if 'enabled_by' in info:
                    print(f"👤 BY: {info['enabled_by']}")
            except:
                pass
                
        print("="*50)
        
def main():
    if len(sys.argv) < 2:
        print("Distinctive Analytics Safety Control System")
        print("\nUsage:")
        print("  python maintenance_mode.py enable [reason]    # Enable maintenance mode")
        print("  python maintenance_mode.py disable            # Disable maintenance mode")
        print("  python maintenance_mode.py status             # Show current status")
        print("  python maintenance_mode.py emergency [reason] # Emergency shutdown")
        print("\nExamples:")
        print("  python maintenance_mode.py enable 'Database update'")
        print("  python maintenance_mode.py emergency 'Security incident'")
        return
        
    controller = LMSSafetyControl()
    command = sys.argv[1].lower()
    
    if command == 'enable':
        reason = sys.argv[2] if len(sys.argv) > 2 else "Manual maintenance"
        controller.enable_maintenance(reason)
        
    elif command == 'disable':
        controller.disable_maintenance()
        
    elif command == 'status':
        controller.show_status()
        
    elif command == 'emergency':
        reason = sys.argv[2] if len(sys.argv) > 2 else "Emergency shutdown"
        controller.emergency_shutdown(reason)
        
    else:
        print(f"❌ Unknown command: {command}")
        print("Use: enable, disable, status, or emergency")

if __name__ == "__main__":
    main()