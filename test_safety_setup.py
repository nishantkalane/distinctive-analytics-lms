#!/usr/bin/env python3
"""
Safety System Setup and Test
============================

Quick setup and testing script for the LMS safety system.
"""

import os
import sys
from pathlib import Path

def test_safety_system():
    """Test the safety system components"""
    
    print("🛡️  Distinctive Analytics Safety System - Test & Demo")
    print("=" * 60)
    
    try:
        # Test imports
        print("1️⃣  Testing imports...")
        from safety_system import SafetyConfig, SafetyAuth, SafetyController
        print("   ✅ All components imported successfully")
        
        # Test configuration
        print("\n2️⃣  Testing configuration...")
        config = SafetyConfig()
        print(f"   ✅ Config initialized: {config.config_file}")
        print(f"   📂 Safety directory: {config.safety_dir}")
        
        # Test authentication setup
        print("\n3️⃣  Testing authentication...")
        auth = SafetyAuth(config)
        print(f"   🔐 Auth configured: {auth.is_configured()}")
        
        # Test controller
        print("\n4️⃣  Testing controller...")
        controller = SafetyController(config)
        status = controller.get_system_status()
        print(f"   📊 System status: {status['message']}")
        
        print("\n✅ All tests passed!")
        print("\n🚀 NEXT STEPS:")
        print("   1. Run: python safety_cli.py setup")
        print("   2. Run: python safety_cli.py login")
        print("   3. Run: python safety_cli.py status")
        
    except Exception as e:
        print(f"❌ Error during testing: {e}")
        print(f"   Stack trace: {sys.exc_info()}")
        return False
    
    return True

def show_structure():
    """Show the safety system structure"""
    
    print("\n📁 SAFETY SYSTEM STRUCTURE:")
    print("=" * 40)
    
    base_dir = Path(__file__).parent
    safety_dir = base_dir / 'safety_system'
    
    print(f"📂 {base_dir.name}/")
    print(f"├── 📄 safety_cli.py          # Main CLI interface")
    print(f"├── 📂 safety_system/         # Core system")
    print(f"│   ├── 📄 __init__.py         # Package init")
    print(f"│   ├── 📄 config.py           # Configuration")
    print(f"│   ├── 📄 auth.py             # Authentication")
    print(f"│   ├── 📄 controller.py       # Main controller")
    print(f"│   └── 📄 logger.py           # Logging system")
    print(f"├── 📄 core/middleware.py      # Django integration")
    print(f"└── 📄 MAINTENANCE_MODE        # Status files (when active)")

def show_usage_guide():
    """Show comprehensive usage guide"""
    
    print("\n📖 USAGE GUIDE:")
    print("=" * 30)
    
    print("\n🔧 SETUP (First Time):")
    print("   python safety_cli.py setup")
    print("   └── Creates secure password protection")
    
    print("\n🔐 AUTHENTICATION:")
    print("   python safety_cli.py login")
    print("   └── Returns session token for operations")
    
    print("\n📊 MONITORING:")
    print("   python safety_cli.py status     # Quick status")
    print("   python safety_cli.py dashboard  # Full dashboard")
    
    print("\n🛠️  MAINTENANCE OPERATIONS:")
    print("   python safety_cli.py maintenance 'Database update'")
    print("   python safety_cli.py restore")
    
    print("\n🚨 EMERGENCY OPERATIONS:")
    print("   python safety_cli.py emergency 'Security incident'")
    print("   python safety_cli.py restore")
    
    print("\n🔑 PASSWORD MANAGEMENT:")
    print("   python safety_cli.py change-password")
    print("   python safety_cli.py reset")
    
    print("\n📋 SECURITY FEATURES:")
    print("   ✅ Password protection with complexity requirements")
    print("   ✅ Session-based authentication (30-minute timeout)")
    print("   ✅ Failed attempt lockout (3 attempts, 15-minute lock)")
    print("   ✅ Comprehensive logging and audit trail")
    print("   ✅ Emergency override capabilities")
    print("   ✅ Django middleware integration")
    
def main():
    """Main function"""
    
    print("🛡️  Distinctive Analytics Safety System")
    print("=" * 50)
    print("Advanced security and maintenance control system")
    print()
    
    # Show structure
    show_structure()
    
    # Test system
    if test_safety_system():
        # Show usage guide
        show_usage_guide()
        
        print("\n" + "=" * 60)
        print("🎯 READY TO USE!")
        print("   Start with: python safety_cli.py setup")
        print("=" * 60)
    
    return 0

if __name__ == "__main__":
    sys.exit(main())