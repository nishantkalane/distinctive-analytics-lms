#!/usr/bin/env python3
"""
Simple Stealth Setup
====================

Creates basic stealth access for the safety system.
"""

import os
import sys
import hashlib
import secrets
from pathlib import Path

def create_stealth_setup():
    """Create stealth access setup"""
    
    print("Creating Stealth Access...")
    print("=" * 30)
    
    base_dir = Path(__file__).parent
    
    # 1. Create hidden CLI
    hash_base = "skylearn_admin_portal"
    filename_hash = hashlib.sha256(hash_base.encode()).hexdigest()[:12]
    hidden_cli = base_dir / f"admin_{filename_hash}.py"
    
    hidden_cli_content = '''#!/usr/bin/env python3
"""
System Administration Tool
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
    
    with open(hidden_cli, 'w', encoding='utf-8') as f:
        f.write(hidden_cli_content)
    
    print(f"✅ Hidden CLI created: {hidden_cli.name}")
    
    # 2. Create web protection
    htaccess_content = '''
# Distinctive Analytics Safety System Protection
<Files "safety_*">
    Order Allow,Deny
    Deny from all
</Files>

<Files "maintenance_*">
    Order Allow,Deny
    Deny from all
</Files>

<Files "admin_*.py">
    Order Allow,Deny
    Deny from all
</Files>

<DirectoryMatch "safety_system">
    Order Allow,Deny
    Deny from all
</DirectoryMatch>
'''
    
    htaccess_file = base_dir / 'safety_htaccess_rules.txt'
    with open(htaccess_file, 'w', encoding='utf-8') as f:
        f.write(htaccess_content)
    
    print(f"✅ Web protection rules: {htaccess_file.name}")
    
    # 3. Create access guide
    access_guide = f'''# Distinctive Analytics Safety System - Quick Access Guide

## CONFIDENTIAL - ADMINISTRATORS ONLY

### Hidden Access Method:

1. Use the hidden CLI file: {hidden_cli.name}

   Commands:
   python {hidden_cli.name} --admin-access setup
   python {hidden_cli.name} --admin-access login  
   python {hidden_cli.name} --admin-access status
   python {hidden_cli.name} --admin-access maintenance "reason"
   python {hidden_cli.name} --admin-access emergency "reason"
   python {hidden_cli.name} --admin-access restore

2. Backup access (if needed):
   python safety_cli.py [command]

### Security Features Active:

- Hidden CLI filename (obfuscated)
- Web access blocking rules created
- Original files remain functional
- Multiple protection layers

### Web Protection:

Add contents of safety_htaccess_rules.txt to your .htaccess file
to block web access to safety system files.

### Emergency Access:

If hidden CLI fails, direct access still works:
python safety_cli.py [command]

---
Keep this information secure and confidential.
'''
    
    guide_file = base_dir / 'STEALTH_ACCESS_GUIDE.txt'
    with open(guide_file, 'w', encoding='utf-8') as f:
        f.write(access_guide)
    
    print(f"✅ Access guide created: {guide_file.name}")
    
    print("\n" + "=" * 50)
    print("STEALTH MODE ACTIVATED")
    print("=" * 50)
    print("✅ Safety system hidden from regular users")
    print(f"✅ Use: python {hidden_cli.name} --admin-access [command]")
    print("✅ Web protection rules created")
    print("✅ Access guide available")
    print("\n🔒 Check STEALTH_ACCESS_GUIDE.txt for usage")

if __name__ == "__main__":
    create_stealth_setup()