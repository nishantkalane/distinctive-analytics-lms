"""
Safety System Controller
========================

Main controller for LMS safety operations.
Handles maintenance mode, emergency shutdown, and system monitoring.
"""

import json
from datetime import datetime
from .config import SafetyConfig
from .auth import SafetyAuth
from .logger import SafetyLogger

class SafetyController:
    """Main controller for safety system operations"""
    
    def __init__(self, config=None):
        self.config = config or SafetyConfig()
        self.auth = SafetyAuth(self.config)
        self.logger = SafetyLogger(self.config)
    
    def enable_maintenance(self, reason, session_token, user_id=None):
        """Enable maintenance mode with authentication"""
        if not self.auth.verify_session(session_token):
            raise ValueError("Authentication required")
        
        if self.config.get_setting('require_reason', True) and not reason.strip():
            raise ValueError("Reason is required")
        
        user_id = user_id or self._get_session_user(session_token)
        
        # Create maintenance info
        maintenance_info = {
            'enabled': True,
            'type': 'maintenance',
            'reason': reason,
            'enabled_at': datetime.now().isoformat(),
            'enabled_by': user_id,
            'session_token': session_token
        }
        
        # Create maintenance file
        with open(self.config.maintenance_file, 'w') as f:
            f.write(f"MAINTENANCE MODE ENABLED\n")
            f.write(f"Reason: {reason}\n")
            f.write(f"Time: {maintenance_info['enabled_at']}\n")
            f.write(f"By: {user_id}\n")
        
        # Update status
        with open(self.config.status_file, 'w') as f:
            json.dump(maintenance_info, f, indent=2)
        
        # Log event
        self.logger.log_event('maintenance_enable', 'SUCCESS', f'Maintenance mode enabled: {reason}', user_id)
        
        return {
            'status': 'success',
            'message': 'Maintenance mode enabled',
            'details': maintenance_info
        }
    
    def enable_emergency(self, reason, session_token, user_id=None):
        """Enable emergency shutdown with authentication"""
        if not self.auth.verify_session(session_token):
            raise ValueError("Authentication required")
        
        user_id = user_id or self._get_session_user(session_token)
        
        # Create emergency info
        emergency_info = {
            'enabled': True,
            'type': 'emergency',
            'reason': reason,
            'enabled_at': datetime.now().isoformat(),
            'enabled_by': user_id,
            'session_token': session_token
        }
        
        # Create maintenance and emergency files
        with open(self.config.maintenance_file, 'w') as f:
            f.write(f"EMERGENCY SHUTDOWN ACTIVE\n")
            f.write(f"Reason: {reason}\n")
            f.write(f"Time: {emergency_info['enabled_at']}\n")
            f.write(f"By: {user_id}\n")
        
        with open(self.config.emergency_file, 'w') as f:
            f.write(f"EMERGENCY LOCK ENGAGED\n")
            f.write(f"Contact system administrator\n")
            f.write(f"Time: {emergency_info['enabled_at']}\n")
        
        # Update status
        with open(self.config.status_file, 'w') as f:
            json.dump(emergency_info, f, indent=2)
        
        # Log event
        self.logger.log_event('emergency_enable', 'EMERGENCY', f'Emergency shutdown: {reason}', user_id)
        
        return {
            'status': 'success',
            'message': 'Emergency shutdown activated',
            'details': emergency_info
        }
    
    def disable_system(self, session_token, user_id=None):
        """Disable maintenance/emergency mode with authentication"""
        if not self.auth.verify_session(session_token):
            raise ValueError("Authentication required")
        
        user_id = user_id or self._get_session_user(session_token)
        
        if not self.is_system_disabled():
            return {
                'status': 'info',
                'message': 'System is already enabled'
            }
        
        # Get current status for logging
        current_status = self.get_system_status()
        
        # Remove system files
        files_removed = []
        if self.config.maintenance_file.exists():
            self.config.maintenance_file.unlink()
            files_removed.append('maintenance')
        
        if self.config.emergency_file.exists():
            self.config.emergency_file.unlink()
            files_removed.append('emergency')
        
        # Update status
        restore_info = {
            'enabled': False,
            'restored_at': datetime.now().isoformat(),
            'restored_by': user_id,
            'previous_mode': current_status.get('mode', 'unknown')
        }
        
        with open(self.config.status_file, 'w') as f:
            json.dump(restore_info, f, indent=2)
        
        # Log event
        mode_type = 'emergency' if 'emergency' in files_removed else 'maintenance'
        self.logger.log_event(f'{mode_type}_disable', 'SUCCESS', f'System restored to normal operation', user_id)
        
        return {
            'status': 'success',
            'message': 'System restored to normal operation',
            'details': restore_info
        }
    
    def get_system_status(self):
        """Get current system status"""
        status = {
            'timestamp': datetime.now().isoformat(),
            'system_enabled': not self.is_system_disabled()
        }
        
        if self.config.emergency_file.exists():
            status.update({
                'mode': 'emergency',
                'disabled': True,
                'message': 'Emergency shutdown active'
            })
        elif self.config.maintenance_file.exists():
            status.update({
                'mode': 'maintenance',
                'disabled': True,
                'message': 'Maintenance mode enabled'
            })
        else:
            status.update({
                'mode': 'normal',
                'disabled': False,
                'message': 'System operational'
            })
        
        # Add detailed info if available
        if self.config.status_file.exists():
            try:
                with open(self.config.status_file, 'r') as f:
                    status_details = json.load(f)
                    status['details'] = status_details
            except:
                pass
        
        return status
    
    def is_system_disabled(self):
        """Check if system is currently disabled"""
        return self.config.maintenance_file.exists() or self.config.emergency_file.exists()
    
    def get_dashboard_info(self, session_token):
        """Get comprehensive dashboard information"""
        if not self.auth.verify_session(session_token):
            raise ValueError("Authentication required")
        
        system_status = self.get_system_status()
        auth_status = self.auth.get_auth_status()
        event_summary = self.logger.get_event_summary(hours=24)
        
        return {
            'system': system_status,
            'authentication': auth_status,
            'events': event_summary,
            'configuration': {
                'version': self.config.config.get('version'),
                'settings': self.config.config.get('settings', {}),
                'paths': {
                    'maintenance_file': str(self.config.maintenance_file),
                    'emergency_file': str(self.config.emergency_file),
                    'log_file': str(self.config.log_file)
                }
            }
        }
    
    def _get_session_user(self, session_token):
        """Get user ID from session token"""
        session_info = self.auth.get_session_info(session_token)
        return session_info['user_id'] if session_info else 'unknown'
    
    def validate_operation(self, operation, session_token):
        """Validate if operation is allowed"""
        if not self.auth.verify_session(session_token):
            return False, "Authentication required"
        
        # Check if emergency mode prevents certain operations
        if self.config.emergency_file.exists() and operation != 'disable':
            return False, "Emergency mode active - only disable operation allowed"
        
        return True, "Operation allowed"