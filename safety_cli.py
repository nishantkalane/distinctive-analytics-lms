#!/usr/bin/env python3
"""
Distinctive Analytics Safety System CLI
==============================

Secure command-line interface for LMS safety operations.
Includes password protection, session management, and comprehensive controls.

Usage:
    python safety_cli.py setup                    # Initial password setup
    python safety_cli.py login                    # Authenticate and get session
    python safety_cli.py status                   # Check system status
    python safety_cli.py maintenance [reason]     # Enable maintenance mode
    python safety_cli.py emergency [reason]       # Emergency shutdown
    python safety_cli.py restore                  # Restore normal operation
    python safety_cli.py dashboard                # Show dashboard information
    python safety_cli.py change-password          # Change password
    python safety_cli.py reset                    # Reset authentication

Security Features:
- Password-protected access
- Session-based authentication
- Failed attempt lockout
- Comprehensive logging
- Emergency override capabilities

Author: Distinctive Analytics Development Team
Version: 1.0
"""

import os
import sys
import getpass
from pathlib import Path

# Add safety_system to Python path
sys.path.insert(0, str(Path(__file__).parent))

from safety_system import SafetyConfig, SafetyAuth, SafetyController

class SafetyCLI:
    """Command-line interface for safety system"""
    
    def __init__(self):
        self.config = SafetyConfig()
        self.auth = SafetyAuth(self.config)
        self.controller = SafetyController(self.config)
        self.session_token = None
    
    def run(self, args):
        """Main CLI entry point"""
        if len(args) < 2:
            self.show_help()
            return
        
        command = args[1].lower()
        
        try:
            if command == 'setup':
                self.setup_password()
            elif command == 'login':
                self.login()
            elif command == 'status':
                self.show_status()
            elif command == 'maintenance':
                reason = ' '.join(args[2:]) if len(args) > 2 else None
                self.enable_maintenance(reason)
            elif command == 'emergency':
                reason = ' '.join(args[2:]) if len(args) > 2 else None
                self.enable_emergency(reason)
            elif command == 'restore':
                self.restore_system()
            elif command == 'dashboard':
                self.show_dashboard()
            elif command == 'change-password':
                self.change_password()
            elif command == 'reset':
                self.reset_authentication()
            elif command == 'help':
                self.show_help()
            else:
                print(f"❌ Unknown command: {command}")
                self.show_help()
        
        except Exception as e:
            print(f"❌ Error: {e}")
            return 1
        
        return 0
    
    def setup_password(self):
        """Initial password setup"""
        print("🔐 Distinctive Analytics Safety System - Initial Setup")
        print("=" * 50)
        
        if self.auth.is_configured():
            print("❌ Authentication is already configured.")
            print("   Use 'change-password' to change the password.")
            return
        
        print("Setting up password protection for safety system...")
        print("Password requirements:")
        print("- Minimum 8 characters")
        print("- Must contain special characters (!@#$%^&*()_+-=[]{}|;:,.<>?)")
        print()
        
        while True:
            password = getpass.getpass("Enter new password: ")
            confirm = getpass.getpass("Confirm password: ")
            
            try:
                self.auth.setup_password(password, confirm)
                print("✅ Password configured successfully!")
                print("   Use 'python safety_cli.py login' to authenticate.")
                break
            except ValueError as e:
                print(f"❌ {e}")
                print("Please try again.\n")
    
    def login(self):
        """User authentication"""
        print("🔐 Distinctive Analytics Safety System - Authentication")
        print("=" * 50)
        
        if not self.auth.is_configured():
            print("❌ Authentication not configured.")
            print("   Use 'python safety_cli.py setup' first.")
            return
        
        # Check auth status
        auth_status = self.auth.get_auth_status()
        if not auth_status['valid']:
            print(f"❌ {auth_status['message']}")
            return
        
        if auth_status['locked']:
            print("🔒 Account is temporarily locked due to failed attempts.")
            return
        
        if auth_status['password_expired']:
            print("⏰ Password has expired. Please reset authentication.")
            return
        
        password = getpass.getpass("Enter password: ")
        
        try:
            session_token = self.auth.authenticate(password)
            if session_token:
                print("✅ Authentication successful!")
                print(f"Session token: {session_token}")
                print("   Save this token for subsequent operations.")
                
                # Store session for this CLI session
                self.session_token = session_token
                return session_token
            else:
                print("❌ Authentication failed.")
        
        except ValueError as e:
            print(f"❌ {e}")
    
    def show_status(self):
        """Show system status (no authentication required)"""
        print("📊 Distinctive Analytics Safety System - Status")
        print("=" * 50)
        
        status = self.controller.get_system_status()
        
        # System status
        if status['disabled']:
            if status['mode'] == 'emergency':
                print("🚨 STATUS: EMERGENCY SHUTDOWN")
                print("⛔ LMS: LOCKED DOWN")
            else:
                print("🔧 STATUS: MAINTENANCE MODE")
                print("⚠️  LMS: DISABLED")
        else:
            print("✅ STATUS: OPERATIONAL")
            print("🎉 LMS: ENABLED")
        
        print(f"📝 MESSAGE: {status['message']}")
        print(f"⏰ CHECKED: {status['timestamp']}")
        
        # Additional details
        if 'details' in status:
            details = status['details']
            if 'enabled_at' in details:
                print(f"🕐 SINCE: {details['enabled_at']}")
            if 'reason' in details:
                print(f"🔍 REASON: {details['reason']}")
            if 'enabled_by' in details:
                print(f"👤 BY: {details['enabled_by']}")
        
        # Authentication status
        auth_status = self.auth.get_auth_status()
        if auth_status['configured']:
            print(f"\n🔐 AUTH: {'LOCKED' if auth_status.get('locked') else 'READY'}")
            if auth_status.get('failed_attempts', 0) > 0:
                print(f"⚠️  Failed attempts: {auth_status['failed_attempts']}")
    
    def enable_maintenance(self, reason):
        """Enable maintenance mode"""
        if not self._ensure_authenticated():
            return
        
        if not reason:
            reason = input("Enter maintenance reason: ").strip()
        
        if not reason:
            print("❌ Reason is required for maintenance mode.")
            return
        
        try:
            result = self.controller.enable_maintenance(reason, self.session_token)
            print("🔧 MAINTENANCE MODE ENABLED")
            print(f"   Reason: {reason}")
            print(f"   Time: {result['details']['enabled_at']}")
            print("\n⚠️  LMS is now DISABLED for all users")
            print("   Use 'python safety_cli.py restore' to re-enable")
        
        except ValueError as e:
            print(f"❌ {e}")
    
    def enable_emergency(self, reason):
        """Enable emergency shutdown"""
        if not self._ensure_authenticated():
            return
        
        if not reason:
            reason = input("Enter emergency reason: ").strip()
        
        if not reason:
            reason = "Emergency shutdown"
        
        # Confirmation for emergency
        confirm = input(f"⚠️  EMERGENCY SHUTDOWN: {reason}\nType 'CONFIRM' to proceed: ")
        if confirm != 'CONFIRM':
            print("❌ Emergency shutdown cancelled.")
            return
        
        try:
            result = self.controller.enable_emergency(reason, self.session_token)
            print("🚨 EMERGENCY SHUTDOWN ACTIVATED")
            print(f"   Reason: {reason}")
            print(f"   Time: {result['details']['enabled_at']}")
            print("\n⛔ LMS is now LOCKED DOWN")
            print("   Emergency lock engaged - manual intervention required")
        
        except ValueError as e:
            print(f"❌ {e}")
    
    def restore_system(self):
        """Restore system to normal operation"""
        if not self._ensure_authenticated():
            return
        
        status = self.controller.get_system_status()
        if not status['disabled']:
            print("✅ LMS is already ENABLED (no maintenance mode active)")
            return
        
        try:
            result = self.controller.disable_system(self.session_token)
            print("✅ SYSTEM RESTORED")
            print(f"   Time: {result['details']['restored_at']}")
            print("\n🎉 LMS is now ENABLED for all users")
        
        except ValueError as e:
            print(f"❌ {e}")
    
    def show_dashboard(self):
        """Show comprehensive dashboard"""
        if not self._ensure_authenticated():
            return
        
        try:
            info = self.controller.get_dashboard_info(self.session_token)
            
            print("📊 Distinctive Analytics Safety Dashboard")
            print("=" * 50)
            
            # System info
            system = info['system']
            print(f"🖥️  SYSTEM: {'ENABLED' if system['system_enabled'] else 'DISABLED'}")
            print(f"📝 STATUS: {system['message']}")
            
            # Event summary
            events = info['events']
            print(f"\n📈 EVENTS (24h): {events['total_events']}")
            if events['authentication_failures'] > 0:
                print(f"⚠️  Auth failures: {events['authentication_failures']}")
            if events['maintenance_activations'] > 0:
                print(f"🔧 Maintenance: {events['maintenance_activations']}")
            if events['emergency_activations'] > 0:
                print(f"🚨 Emergencies: {events['emergency_activations']}")
            
            # Authentication info
            auth = info['authentication']
            print(f"\n🔐 AUTH STATUS: {auth['message']}")
            print(f"👥 Active sessions: {auth['active_sessions']}")
            
            # Configuration
            config = info['configuration']
            print(f"\n⚙️  VERSION: {config['version']}")
            print(f"📂 Log file: {config['paths']['log_file']}")
        
        except ValueError as e:
            print(f"❌ {e}")
    
    def change_password(self):
        """Change password"""
        if not self._ensure_authenticated():
            return
        
        print("🔐 Change Password")
        print("-" * 20)
        
        current = getpass.getpass("Current password: ")
        new_password = getpass.getpass("New password: ")
        confirm = getpass.getpass("Confirm new password: ")
        
        if new_password != confirm:
            print("❌ Passwords do not match.")
            return
        
        try:
            self.auth.change_password(current, new_password, self.session_token)
            print("✅ Password changed successfully!")
            print("   Please authenticate again.")
            self.session_token = None
        
        except ValueError as e:
            print(f"❌ {e}")
    
    def reset_authentication(self):
        """Reset authentication system"""
        print("⚠️  RESET AUTHENTICATION SYSTEM")
        print("This will remove password protection!")
        print()
        
        confirm = input("Type 'RESET' to confirm: ")
        if confirm != 'RESET':
            print("❌ Reset cancelled.")
            return
        
        if self.auth.reset_password():
            print("✅ Authentication system reset.")
            print("   Password protection disabled.")
            print("   Use 'python safety_cli.py setup' to reconfigure.")
        else:
            print("ℹ️  Authentication was not configured.")
    
    def show_help(self):
        """Show help information"""
        print("🛡️  Distinctive Analytics Safety System")
        print("=" * 50)
        print("Secure command-line interface for LMS safety operations.")
        print()
        print("🔧 COMMANDS:")
        print("  setup                    Initial password setup")
        print("  login                    Authenticate and get session")
        print("  status                   Check system status (no auth required)")
        print("  maintenance [reason]     Enable maintenance mode")
        print("  emergency [reason]       Emergency shutdown")
        print("  restore                  Restore normal operation")
        print("  dashboard                Show comprehensive dashboard")
        print("  change-password          Change password")
        print("  reset                    Reset authentication")
        print("  help                     Show this help")
        print()
        print("🔐 WORKFLOW:")
        print("1. python safety_cli.py setup          # First time setup")
        print("2. python safety_cli.py login          # Authenticate")
        print("3. python safety_cli.py maintenance    # Control system")
        print()
        print("📋 EXAMPLES:")
        print("  python safety_cli.py maintenance 'Database update'")
        print("  python safety_cli.py emergency 'Security incident'")
        print("  python safety_cli.py restore")
    
    def _ensure_authenticated(self):
        """Ensure user is authenticated"""
        if not self.auth.is_configured():
            print("❌ Authentication not configured.")
            print("   Use 'python safety_cli.py setup' first.")
            return False
        
        if not self.session_token:
            print("❌ Not authenticated.")
            print("   Use 'python safety_cli.py login' first.")
            return False
        
        if not self.auth.verify_session(self.session_token):
            print("❌ Session expired or invalid.")
            print("   Use 'python safety_cli.py login' to authenticate.")
            self.session_token = None
            return False
        
        return True

def main():
    """Main entry point"""
    cli = SafetyCLI()
    return cli.run(sys.argv)

if __name__ == "__main__":
    sys.exit(main())