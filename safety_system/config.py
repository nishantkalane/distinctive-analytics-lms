"""
Safety System Configuration
===========================

Configuration management for the LMS safety system.
Handles settings, file paths, and security parameters.
"""

import os
import json
import hashlib
import secrets
from pathlib import Path
from datetime import datetime, timedelta

class SafetyConfig:
    """Configuration manager for safety system"""
    
    def __init__(self, base_dir=None):
        self.base_dir = Path(base_dir) if base_dir else Path(__file__).parent.parent
        self.safety_dir = self.base_dir / 'safety_system'
        self.config_file = self.safety_dir / 'config.json'
        self.password_file = self.safety_dir / '.auth'
        self.status_file = self.safety_dir / 'status.json'
        self.log_file = self.safety_dir / 'safety.log'
        
        # System files
        self.maintenance_file = self.base_dir / 'MAINTENANCE_MODE'
        self.emergency_file = self.base_dir / 'EMERGENCY_LOCK'
        
        # Ensure safety directory exists
        self.safety_dir.mkdir(exist_ok=True)
        
        # Load or create configuration
        self.load_config()
    
    def load_config(self):
        """Load configuration from file or create defaults"""
        default_config = {
            'version': '1.0.0',
            'created_at': datetime.now().isoformat(),
            'settings': {
                'max_failed_attempts': 3,
                'lockout_duration_minutes': 15,
                'session_timeout_minutes': 30,
                'require_reason': True,
                'log_all_attempts': True,
                'admin_bypass_enabled': True,
                'emergency_contact': 'admin@distinctiveanalytics.com'
            },
            'security': {
                'password_min_length': 8,
                'require_special_chars': True,
                'password_expiry_days': 90,
                'max_sessions': 3
            }
        }
        
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r') as f:
                    self.config = json.load(f)
                # Merge with defaults for missing keys
                for key, value in default_config.items():
                    if key not in self.config:
                        self.config[key] = value
                    elif isinstance(value, dict):
                        for subkey, subvalue in value.items():
                            if subkey not in self.config[key]:
                                self.config[key][subkey] = subvalue
            except:
                self.config = default_config
        else:
            self.config = default_config
            
        self.save_config()
    
    def save_config(self):
        """Save configuration to file"""
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def get_setting(self, key, default=None):
        """Get a setting value"""
        return self.config.get('settings', {}).get(key, default)
    
    def set_setting(self, key, value):
        """Set a setting value"""
        if 'settings' not in self.config:
            self.config['settings'] = {}
        self.config['settings'][key] = value
        self.save_config()
    
    def get_security_setting(self, key, default=None):
        """Get a security setting value"""
        return self.config.get('security', {}).get(key, default)
    
    def is_password_set(self):
        """Check if password is configured"""
        return self.password_file.exists()
    
    def hash_password(self, password, salt=None):
        """Hash password with salt"""
        if salt is None:
            salt = secrets.token_hex(32)
        
        # Combine password and salt
        combined = f"{password}{salt}".encode('utf-8')
        
        # Hash with SHA-256 multiple times for security
        hashed = hashlib.sha256(combined).hexdigest()
        for _ in range(10000):  # 10,000 iterations
            hashed = hashlib.sha256(hashed.encode('utf-8')).hexdigest()
            
        return f"{salt}${hashed}"
    
    def verify_password(self, password, stored_hash):
        """Verify password against stored hash"""
        try:
            salt, hashed = stored_hash.split('$', 1)
            return self.hash_password(password, salt) == stored_hash
        except:
            return False
    
    def set_password(self, password):
        """Set new password"""
        if len(password) < self.get_security_setting('password_min_length', 8):
            raise ValueError("Password too short")
            
        if self.get_security_setting('require_special_chars', True):
            if not any(c in password for c in '!@#$%^&*()_+-=[]{}|;:,.<>?'):
                raise ValueError("Password must contain special characters")
        
        hashed_password = self.hash_password(password)
        
        auth_data = {
            'password_hash': hashed_password,
            'created_at': datetime.now().isoformat(),
            'expires_at': (datetime.now() + timedelta(days=self.get_security_setting('password_expiry_days', 90))).isoformat(),
            'failed_attempts': 0,
            'locked_until': None
        }
        
        with open(self.password_file, 'w') as f:
            json.dump(auth_data, f, indent=2)
        
        # Secure file permissions (Windows)
        try:
            os.chmod(self.password_file, 0o600)
        except:
            pass
    
    def get_auth_data(self):
        """Get authentication data"""
        if not self.password_file.exists():
            return None
            
        try:
            with open(self.password_file, 'r') as f:
                return json.load(f)
        except:
            return None
    
    def update_auth_data(self, auth_data):
        """Update authentication data"""
        with open(self.password_file, 'w') as f:
            json.dump(auth_data, f, indent=2)
    
    def get_paths(self):
        """Get all system paths"""
        return {
            'base_dir': self.base_dir,
            'safety_dir': self.safety_dir,
            'config_file': self.config_file,
            'password_file': self.password_file,
            'status_file': self.status_file,
            'log_file': self.log_file,
            'maintenance_file': self.maintenance_file,
            'emergency_file': self.emergency_file
        }