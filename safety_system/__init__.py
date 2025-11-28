"""
Distinctive Analytics Safety System
=========================

A comprehensive security and maintenance control system for the LMS.

Components:
- Authentication: Password-protected access
- Maintenance Mode: Controlled system downtime
- Emergency Shutdown: Critical incident response
- Monitoring: System status tracking
- Logging: Comprehensive audit trail

Author: Distinctive Analytics Development Team
Version: 1.0
Created: November 2025
"""

__version__ = "1.0.0"
__author__ = "Distinctive Analytics Development Team"
__description__ = "LMS Safety & Security Control System"

from .auth import SafetyAuth
from .controller import SafetyController
from .config import SafetyConfig

__all__ = ['SafetyAuth', 'SafetyController', 'SafetyConfig']