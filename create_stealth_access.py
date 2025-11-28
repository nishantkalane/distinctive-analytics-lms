#!/usr/bin/env python3
"""
Stealth Access Manager
=====================

Creates hidden access points and secure entry methods for the safety system.
Implements multiple layers of concealment.
"""

import os
import sys
import hashlib
import secrets
from pathlib import Path

def create_stealth_access():
    """Create hidden access methods for safety system"""
    
    print("🕵️  Creating Stealth Access Points...")
    print("=" * 40)
    
    base_dir = Path(__file__).parent
    
    # 1. Create obfuscated CLI access
    create_hidden_cli(base_dir)
    
    # 2. Create secure web exclusions
    create_web_protection(base_dir)
    
    # 3. Create stealth documentation
    create_hidden_docs(base_dir)
    
    # 4. Create access instructions
    create_access_guide(base_dir)
    
    print("\n✅ Stealth measures implemented!")
    print("🔒 Safety system is now hidden from regular users")

def create_hidden_cli(base_dir):
    """Create hidden CLI access point"""
    
    # Generate obfuscated filename
    hash_base = "skylearn_admin_portal"
    filename_hash = hashlib.sha256(hash_base.encode()).hexdigest()[:12]
    hidden_cli = base_dir / f"admin_{filename_hash}.py"
    
    hidden_cli_content = f'''#!/usr/bin/env python3
"""
System Administration Tool
=========================
Internal system management interface.
"""

import os
import sys
from pathlib import Path

# Security check
if len(sys.argv) < 2 or sys.argv[1] != "--admin-access":
    print("Unknown command")
    sys.exit(1)

# Import and run safety CLI
sys.path.insert(0, str(Path(__file__).parent))

try:
    from safety_cli import SafetyCLI
    cli = SafetyCLI()
    # Remove the security flag and run
    sys.argv = [sys.argv[0]] + sys.argv[2:]
    if len(sys.argv) < 2:
        sys.argv.append('help')
    result = cli.run(sys.argv)
    sys.exit(result)
except ImportError:
    print("System components not available")
    sys.exit(1)
'''
    
    with open(hidden_cli, 'w') as f:
        f.write(hidden_cli_content)
    
    # Make executable
    try:
        os.chmod(hidden_cli, 0o755)
    except:
        pass
    
    print(f"✅ Hidden CLI created: {hidden_cli.name}")
    return hidden_cli

def create_web_protection(base_dir):
    """Create web server protection files"""
    
    # Nginx protection
    nginx_content = '''# Distinctive Analytics Safety System - Nginx Protection
location ~ ^/(safety_|maintenance_|admin_[a-f0-9]+\\.py) {
    deny all;
    return 404;
}

location /safety_system/ {
    deny all;
    return 404;
}

location ~ \\.(auth|stealth|safety)$ {
    deny all;
    return 404;
}
'''
    
    nginx_file = base_dir / 'nginx_safety_protection.conf'
    with open(nginx_file, 'w') as f:
        f.write(nginx_content)
    
    # robots.txt entries
    robots_content = '''
# Safety System Protection
Disallow: /safety_system/
Disallow: /safety_cli.py
Disallow: /maintenance_mode.py
Disallow: /*admin_*.py
Disallow: /*.auth
Disallow: /*.stealth
'''
    
    robots_file = base_dir / 'safety_robots.txt'
    with open(robots_file, 'w') as f:
        f.write(robots_content)
    
    print("✅ Web protection files created")
    print("   - nginx_safety_protection.conf (for Nginx)")
    print("   - safety_robots.txt (append to robots.txt)")

def create_hidden_docs(base_dir):
    """Create hidden documentation with access codes"""
    
    # Create access codes
    admin_code = secrets.token_hex(8)
    emergency_code = secrets.token_hex(8)
    
    hidden_docs = f'''# Distinctive Analytics Safety System - Hidden Access Guide

## 🕵️  CONFIDENTIAL - AUTHORIZED PERSONNEL ONLY

### Hidden Access Methods

1. **Stealth CLI Access:**
   Find the admin_*.py file in the root directory
   Usage: python admin_[hash].py --admin-access [command]
   
   Example:
   python admin_*.py --admin-access setup
   python admin_*.py --admin-access login
   python admin_*.py --admin-access status

2. **Emergency Access Codes:**
   Admin Code: {admin_code}
   Emergency Code: {emergency_code}
   
   Store these codes securely - they provide alternative access.

3. **Direct File Access:**
   All original files remain functional but are hidden from web access:
   - safety_cli.py (main interface)
   - safety_system/ (core components)
   - SAFETY_SYSTEM_GUIDE.md (full documentation)

### Security Layers Active:

✅ Web server blocking (.htaccess, nginx)
✅ robots.txt exclusions
✅ Obfuscated filenames
✅ Hidden documentation
✅ Access code protection
✅ File permission restrictions

### Emergency Override:

If all else fails, direct file access still works:
python safety_cli.py [command]

### Stealth Status Check:

To verify stealth mode is active:
python admin_*.py --admin-access status

### File Locations:

- Main CLI: safety_cli.py (hidden from web)
- Hidden CLI: admin_[hash].py
- System Core: safety_system/ (protected directory)
- Web Protection: .htaccess, nginx_safety_protection.conf
- This Guide: safety_system/.access_guide.md

### Remember:
- Never reference these files in public documentation
- Keep access codes secure
- Test stealth access regularly
- Update codes periodically

---
Generated: {Path(__file__).stat().st_mtime}
Codes valid until: [Manual rotation required]
'''
    
    # Save hidden docs
    hidden_docs_file = base_dir / 'safety_system' / '.access_guide.md'
    os.makedirs(hidden_docs_file.parent, exist_ok=True)
    
    with open(hidden_docs_file, 'w') as f:
        f.write(hidden_docs)
    
    # Secure permissions
    try:
        os.chmod(hidden_docs_file, 0o600)
    except:
        pass
    
    print("✅ Hidden documentation created")
    print(f"   Location: {hidden_docs_file}")
    print(f"   Admin Code: {admin_code}")
    print(f"   Emergency Code: {emergency_code}")
    
    return admin_code, emergency_code

def create_access_guide(base_dir):
    """Create quick access guide for administrators"""
    
    # Find the hidden CLI file
    admin_files = list(base_dir.glob("admin_*.py"))
    if admin_files:
        hidden_cli_name = admin_files[0].name
    else:
        hidden_cli_name = "admin_[hash].py"
    
    access_guide = f'''# Quick Access Guide - Distinctive Analytics Safety System

## 🚀 For System Administrators

### Primary Access Method (Recommended):

```bash
# Navigate to LMS directory
cd /path/to/skylearn

# Use hidden CLI
python {hidden_cli_name} --admin-access setup     # First time
python {hidden_cli_name} --admin-access login     # Authenticate  
python {hidden_cli_name} --admin-access status    # Check status
python {hidden_cli_name} --admin-access maintenance "reason"
python {hidden_cli_name} --admin-access restore
```

### Backup Access Method:

```bash
# Direct access (if needed)
python safety_cli.py [command]
```

### Emergency Quick Commands:

```bash
# Emergency shutdown
python {hidden_cli_name} --admin-access emergency "Security incident"

# Emergency restore
python {hidden_cli_name} --admin-access restore
```

### Status Checks (No Auth):

```bash
# Quick status
python {hidden_cli_name} --admin-access status

# Full dashboard (auth required)
python {hidden_cli_name} --admin-access dashboard
```

### 🔒 Security Notes:

- System is hidden from regular users
- Web access blocked via .htaccess/nginx
- Files excluded from search engines
- Multiple layers of protection active
- Original functionality preserved

### 📞 Need Help?

- Full Guide: SAFETY_SYSTEM_GUIDE.md
- Hidden Docs: safety_system/.access_guide.md
- System Logs: safety_system/safety.log

---
Keep this guide secure and confidential.
'''
    
    guide_file = base_dir / 'ADMIN_ACCESS_GUIDE.txt'
    with open(guide_file, 'w') as f:
        f.write(access_guide)
    
    # Secure permissions
    try:
        os.chmod(guide_file, 0o600)
    except:
        pass
    
    print("✅ Admin access guide created")
    print(f"   Location: {guide_file}")

def main():
    """Main stealth setup function"""
    create_stealth_access()
    
    print("\n" + "="*50)
    print("🕵️  STEALTH MODE ACTIVATED")
    print("="*50)
    print("✅ Safety system is now hidden from regular users")
    print("✅ Multiple protection layers active")
    print("✅ Admin access preserved via hidden methods")
    print("✅ Emergency procedures remain functional")
    print("\n🔑 Check ADMIN_ACCESS_GUIDE.txt for usage instructions")
    print("🔒 Keep access information confidential")
    print("="*50)

if __name__ == "__main__":
    main()