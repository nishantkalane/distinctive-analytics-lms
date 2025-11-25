"""
Safety System Authentication
============================

Secure authentication system for LMS safety controls.
Handles password verification, session management, and access control.
"""

import json
import secrets
import hashlib
from datetime import datetime, timedelta
from .config import SafetyConfig
from .logger import SafetyLogger

class SafetyAuth:
    """Authentication handler for safety system"""
    
    def __init__(self, config=None):
        self.config = config or SafetyConfig()
        self.logger = SafetyLogger(self.config)
        self.active_sessions = {}
    
    def is_configured(self):
        """Check if authentication is configured"""
        return self.config.is_password_set()
    
    def setup_password(self, password, confirm_password=None):
        """Initial password setup"""
        if confirm_password and password != confirm_password:
            raise ValueError("Passwords do not match")
            
        if self.is_configured():
            raise ValueError("Password already configured. Use change_password instead.")
        
        try:
            self.config.set_password(password)
            self.logger.log_event('password_setup', 'SUCCESS', 'Initial password configured')
            return True
        except ValueError as e:
            self.logger.log_event('password_setup', 'FAILED', str(e))
            raise
    
    def authenticate(self, password, user_id=None):
        """Authenticate user with password"""
        if not self.is_configured():
            raise ValueError("Authentication not configured")
        
        user_id = user_id or 'system'
        auth_data = self.config.get_auth_data()
        
        if not auth_data:
            self.logger.log_event('authentication', 'FAILED', f'No auth data - User: {user_id}')
            return False
        
        # Check if account is locked
        if self._is_locked(auth_data):
            self.logger.log_event('authentication', 'BLOCKED', f'Account locked - User: {user_id}')
            raise ValueError("Account is temporarily locked due to failed attempts")
        
        # Check password expiry
        if self._is_password_expired(auth_data):
            self.logger.log_event('authentication', 'EXPIRED', f'Password expired - User: {user_id}')
            raise ValueError("Password has expired")
        
        # Verify password
        if self.config.verify_password(password, auth_data['password_hash']):
            # Reset failed attempts on successful login
            auth_data['failed_attempts'] = 0
            auth_data['locked_until'] = None
            auth_data['last_login'] = datetime.now().isoformat()
            self.config.update_auth_data(auth_data)
            
            # Create session
            session_token = self._create_session(user_id)
            
            self.logger.log_event('authentication', 'SUCCESS', f'User authenticated - User: {user_id}')
            return session_token
        else:
            # Increment failed attempts
            auth_data['failed_attempts'] = auth_data.get('failed_attempts', 0) + 1
            
            # Lock account if too many failures
            max_attempts = self.config.get_setting('max_failed_attempts', 3)
            if auth_data['failed_attempts'] >= max_attempts:
                lockout_duration = self.config.get_setting('lockout_duration_minutes', 15)
                auth_data['locked_until'] = (datetime.now() + timedelta(minutes=lockout_duration)).isoformat()
                
            self.config.update_auth_data(auth_data)
            
            self.logger.log_event('authentication', 'FAILED', f'Invalid password - User: {user_id} - Attempts: {auth_data["failed_attempts"]}')
            return False
    
    def verify_session(self, session_token):
        """Verify if session is valid"""
        if not session_token or session_token not in self.active_sessions:
            return False
            
        session = self.active_sessions[session_token]
        
        # Check if session has expired
        if datetime.now() > session['expires_at']:
            self._destroy_session(session_token)
            return False
            
        # Extend session
        session_timeout = self.config.get_setting('session_timeout_minutes', 30)
        session['expires_at'] = datetime.now() + timedelta(minutes=session_timeout)
        
        return True
    
    def change_password(self, current_password, new_password, session_token):
        """Change password with current password verification"""
        if not self.verify_session(session_token):
            raise ValueError("Invalid or expired session")
            
        # Verify current password
        if not self.authenticate(current_password):
            raise ValueError("Current password is incorrect")
        
        try:
            self.config.set_password(new_password)
            self._destroy_all_sessions()  # Force re-authentication
            self.logger.log_event('password_change', 'SUCCESS', 'Password changed successfully')
            return True
        except ValueError as e:
            self.logger.log_event('password_change', 'FAILED', str(e))
            raise
    
    def reset_password(self):
        """Reset password (removes authentication requirement)"""
        if self.config.password_file.exists():
            self.config.password_file.unlink()
            self._destroy_all_sessions()
            self.logger.log_event('password_reset', 'SUCCESS', 'Password reset - authentication disabled')
            return True
        return False
    
    def get_session_info(self, session_token):
        """Get session information"""
        if session_token in self.active_sessions:
            session = self.active_sessions[session_token]
            return {
                'user_id': session['user_id'],
                'created_at': session['created_at'].isoformat(),
                'expires_at': session['expires_at'].isoformat(),
                'is_valid': self.verify_session(session_token)
            }
        return None
    
    def _create_session(self, user_id):
        """Create new session"""
        session_token = secrets.token_urlsafe(32)
        session_timeout = self.config.get_setting('session_timeout_minutes', 30)
        
        # Check session limit
        max_sessions = self.config.get_security_setting('max_sessions', 3)
        user_sessions = [s for s in self.active_sessions.values() if s['user_id'] == user_id]
        
        if len(user_sessions) >= max_sessions:
            # Remove oldest session
            oldest_session = min(user_sessions, key=lambda s: s['created_at'])
            oldest_token = next(token for token, session in self.active_sessions.items() 
                              if session == oldest_session)
            self._destroy_session(oldest_token)
        
        self.active_sessions[session_token] = {
            'user_id': user_id,
            'created_at': datetime.now(),
            'expires_at': datetime.now() + timedelta(minutes=session_timeout)
        }
        
        return session_token
    
    def _destroy_session(self, session_token):
        """Destroy session"""
        if session_token in self.active_sessions:
            del self.active_sessions[session_token]
    
    def _destroy_all_sessions(self):
        """Destroy all sessions"""
        self.active_sessions.clear()
    
    def _is_locked(self, auth_data):
        """Check if account is locked"""
        locked_until = auth_data.get('locked_until')
        if not locked_until:
            return False
            
        try:
            locked_until_dt = datetime.fromisoformat(locked_until)
            return datetime.now() < locked_until_dt
        except:
            return False
    
    def _is_password_expired(self, auth_data):
        """Check if password has expired"""
        expires_at = auth_data.get('expires_at')
        if not expires_at:
            return False
            
        try:
            expires_at_dt = datetime.fromisoformat(expires_at)
            return datetime.now() > expires_at_dt
        except:
            return False
    
    def get_auth_status(self):
        """Get authentication status information"""
        if not self.is_configured():
            return {
                'configured': False,
                'message': 'Authentication not configured'
            }
            
        auth_data = self.config.get_auth_data()
        if not auth_data:
            return {
                'configured': True,
                'valid': False,
                'message': 'Authentication data corrupted'
            }
            
        status = {
            'configured': True,
            'valid': True,
            'locked': self._is_locked(auth_data),
            'password_expired': self._is_password_expired(auth_data),
            'failed_attempts': auth_data.get('failed_attempts', 0),
            'active_sessions': len(self.active_sessions)
        }
        
        if status['locked']:
            status['message'] = 'Account is temporarily locked'
        elif status['password_expired']:
            status['message'] = 'Password has expired'
        else:
            status['message'] = 'Authentication system operational'
            
        return status