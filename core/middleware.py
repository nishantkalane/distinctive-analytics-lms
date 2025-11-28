"""
Maintenance Mode Middleware for Distinctive Analytics
===========================================

This middleware checks for maintenance mode and blocks access when enabled.
Automatically integrated into Django request processing.

Features:
- Checks for maintenance mode file
- Emergency lockdown support
- Custom maintenance page
- Admin bypass capability
- Logging of access attempts during maintenance

Author: Distinctive Analytics Development Team
"""

import os
import json
import logging
from django.http import HttpResponse
from django.shortcuts import render
from django.conf import settings
from django.utils.deprecation import MiddlewareMixin
from pathlib import Path

# Import safety system
try:
    from safety_system import SafetyController
except ImportError:
    SafetyController = None

logger = logging.getLogger(__name__)

class MaintenanceModeMiddleware(MiddlewareMixin):
    """Middleware to handle maintenance mode for the entire LMS"""
    
    def __init__(self, get_response=None):
        self.get_response = get_response
        self.base_dir = Path(settings.BASE_DIR)
        self.maintenance_file = self.base_dir / 'MAINTENANCE_MODE'
        self.emergency_file = self.base_dir / 'EMERGENCY_LOCK'
        self.status_file = self.base_dir / 'safety_system' / 'status.json'
        
        # Initialize safety controller if available
        self.safety_controller = None
        if SafetyController:
            try:
                self.safety_controller = SafetyController()
            except:
                pass
        
        super().__init__(get_response)
    
    def process_request(self, request):
        """Check if maintenance mode is enabled before processing request"""
        
        # Skip maintenance check for superusers (admin bypass)
        if hasattr(request, 'user') and request.user.is_authenticated and request.user.is_superuser:
            return None
            
        # Skip for static files and admin media
        if request.path.startswith('/static/') or request.path.startswith('/media/'):
            return None
            
        # Check for emergency lockdown
        if self.emergency_file.exists():
            logger.warning(f"Emergency lockdown - blocked access from {request.META.get('REMOTE_ADDR')}")
            return self._render_emergency_page(request)
            
        # Check for maintenance mode
        if self.maintenance_file.exists():
            logger.info(f"Maintenance mode - blocked access from {request.META.get('REMOTE_ADDR')}")
            return self._render_maintenance_page(request)
            
        return None
    
    def _render_maintenance_page(self, request):
        """Render maintenance mode page"""
        maintenance_info = self._get_maintenance_info()
        
        # Try to render custom template, fallback to basic HTML
        try:
            return render(request, 'maintenance.html', {
                'maintenance_info': maintenance_info,
                'title': 'System Maintenance'
            }, status=503)
        except:
            return HttpResponse(self._get_maintenance_html(maintenance_info), 
                              content_type='text/html', status=503)
    
    def _render_emergency_page(self, request):
        """Render emergency shutdown page"""
        emergency_info = self._get_maintenance_info()
        
        try:
            return render(request, 'emergency.html', {
                'emergency_info': emergency_info,
                'title': 'Emergency Shutdown'
            }, status=503)
        except:
            return HttpResponse(self._get_emergency_html(emergency_info), 
                              content_type='text/html', status=503)
    
    def _get_maintenance_info(self):
        """Get maintenance information from status file"""
        default_info = {
            'reason': 'System maintenance in progress',
            'enabled_at': 'Recently',
            'enabled_by': 'System Administrator'
        }
        
        if not self.status_file.exists():
            return default_info
            
        try:
            with open(self.status_file, 'r') as f:
                return json.load(f)
        except:
            return default_info
    
    def _get_maintenance_html(self, info):
        """Generate maintenance mode HTML"""
        return f'''
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Distinctive Analytics - Maintenance Mode</title>
            <style>
                body {{ 
                    font-family: 'Segoe UI', system-ui, sans-serif;
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    margin: 0; padding: 0; min-height: 100vh;
                    display: flex; align-items: center; justify-content: center;
                }}
                .container {{ 
                    background: white; border-radius: 20px; padding: 3rem;
                    box-shadow: 0 20px 40px rgba(0,0,0,0.1);
                    text-align: center; max-width: 500px;
                }}
                .icon {{ font-size: 4rem; margin-bottom: 1rem; }}
                h1 {{ color: #333; margin-bottom: 1rem; }}
                .info {{ background: #f8f9fa; padding: 1.5rem; border-radius: 10px; margin: 1rem 0; }}
                .info strong {{ color: #495057; }}
                .footer {{ margin-top: 2rem; color: #6c757d; font-size: 0.9rem; }}
                .pulse {{ animation: pulse 2s infinite; }}
                @keyframes pulse {{ 0% {{ opacity: 1; }} 50% {{ opacity: 0.5; }} 100% {{ opacity: 1; }} }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="icon pulse">🔧</div>
                <h1>System Maintenance</h1>
                <p>Distinctive Analytics is temporarily unavailable for maintenance.</p>
                
                <div class="info">
                    <p><strong>Reason:</strong> {info.get('reason', 'System maintenance')}</p>
                    <p><strong>Started:</strong> {info.get('enabled_at', 'Recently')}</p>
                    <p><strong>By:</strong> {info.get('enabled_by', 'System Administrator')}</p>
                </div>
                
                <p>We'll be back online shortly. Thank you for your patience!</p>
                
                <div class="footer">
                    <p>🚀 Distinctive Analytics Learning Management System</p>
                </div>
            </div>
        </body>
        </html>
        '''
    
    def _get_emergency_html(self, info):
        """Generate emergency shutdown HTML"""
        return f'''
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Distinctive Analytics - Emergency Shutdown</title>
            <style>
                body {{ 
                    font-family: 'Segoe UI', system-ui, sans-serif;
                    background: linear-gradient(135deg, #ff6b6b 0%, #ee5a24 100%);
                    margin: 0; padding: 0; min-height: 100vh;
                    display: flex; align-items: center; justify-content: center;
                }}
                .container {{ 
                    background: white; border-radius: 20px; padding: 3rem;
                    box-shadow: 0 20px 40px rgba(0,0,0,0.1);
                    text-align: center; max-width: 500px; border: 3px solid #ff6b6b;
                }}
                .icon {{ font-size: 4rem; margin-bottom: 1rem; color: #ff6b6b; }}
                h1 {{ color: #d63031; margin-bottom: 1rem; }}
                .info {{ background: #fff5f5; padding: 1.5rem; border-radius: 10px; margin: 1rem 0; border-left: 4px solid #ff6b6b; }}
                .info strong {{ color: #d63031; }}
                .footer {{ margin-top: 2rem; color: #6c757d; font-size: 0.9rem; }}
                .blink {{ animation: blink 1s infinite; }}
                @keyframes blink {{ 0% {{ opacity: 1; }} 50% {{ opacity: 0.3; }} 100% {{ opacity: 1; }} }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="icon blink">🚨</div>
                <h1>Emergency Shutdown</h1>
                <p>Distinctive Analytics has been temporarily shut down due to an emergency situation.</p>
                
                <div class="info">
                    <p><strong>Reason:</strong> {info.get('reason', 'Emergency situation')}</p>
                    <p><strong>Started:</strong> {info.get('enabled_at', 'Recently')}</p>
                    <p><strong>Status:</strong> System Locked</p>
                </div>
                
                <p>Please contact the system administrator for more information.</p>
                
                <div class="footer">
                    <p>🚀 Distinctive Analytics Learning Management System</p>
                    <p>Emergency Contact: admin@distinctiveanalytics.com</p>
                </div>
            </div>
        </body>
        </html>
        '''