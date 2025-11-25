#!/usr/bin/env python3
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
