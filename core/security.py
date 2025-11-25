"""
Security Enhancement Middleware and Utilities
Implements rate limiting, input sanitization, and other security measures
"""

import time
import hashlib
from collections import defaultdict
from django.core.cache import cache
from django.http import HttpResponse
from django.utils.deprecation import MiddlewareMixin
from django.conf import settings
import re
import html

class RateLimitMiddleware(MiddlewareMixin):
    """
    Rate limiting middleware to prevent abuse
    """
    
    def __init__(self, get_response):
        self.get_response = get_response
        self.rate_limits = defaultdict(list)
        super().__init__(get_response)
    
    def process_request(self, request):
        # Skip rate limiting for static files and admin
        if (request.path.startswith('/static/') or 
            request.path.startswith('/media/') or
            request.path.startswith('/admin/')):
            return None
            
        # Get client IP
        ip = self.get_client_ip(request)
        current_time = time.time()
        
        # Rate limiting configuration
        if request.path.startswith('/coding-quiz/api/'):
            # API endpoints: 100 requests per minute
            limit, window = 100, 60
        elif request.method == 'POST':
            # POST requests: 30 requests per minute
            limit, window = 30, 60
        else:
            # General requests: 200 requests per minute
            limit, window = 200, 60
        
        # Check rate limit
        cache_key = f"rate_limit:{ip}:{request.path}"
        requests = cache.get(cache_key, [])
        
        # Remove old requests
        requests = [req_time for req_time in requests if current_time - req_time < window]
        
        if len(requests) >= limit:
            response = HttpResponse(
                "Rate limit exceeded. Please try again later.",
                content_type="text/plain",
                status=429
            )
            return response
        
        # Add current request
        requests.append(current_time)
        cache.set(cache_key, requests, window)
        
        return None
    
    def get_client_ip(self, request):
        """Get client IP address"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip

class SecurityHeadersMiddleware(MiddlewareMixin):
    """
    Add security headers to responses
    """
    
    def process_response(self, request, response):
        # Content Security Policy
        response['Content-Security-Policy'] = (
            "default-src 'self'; "
            "script-src 'self' 'unsafe-inline' 'unsafe-eval' "
            "https://cdnjs.cloudflare.com https://cdn.jsdelivr.net; "
            "style-src 'self' 'unsafe-inline' "
            "https://cdnjs.cloudflare.com https://fonts.googleapis.com; "
            "font-src 'self' https://fonts.gstatic.com; "
            "img-src 'self' data: https:; "
            "connect-src 'self';"
        )
        
        # Other security headers
        response['X-Content-Type-Options'] = 'nosniff'
        response['X-Frame-Options'] = 'DENY'
        response['X-XSS-Protection'] = '1; mode=block'
        response['Referrer-Policy'] = 'strict-origin-when-cross-origin'
        
        # Only add HSTS in production with HTTPS
        if not settings.DEBUG and request.is_secure():
            response['Strict-Transport-Security'] = 'max-age=31536000; includeSubDomains'
        
        return response

class InputSanitizer:
    """
    Input sanitization utilities
    """
    
    # Patterns for potentially dangerous input
    DANGEROUS_PATTERNS = [
        r'<script[^>]*>.*?</script>',  # Script tags
        r'javascript:',                # JavaScript URLs
        r'on\w+\s*=',                 # Event handlers
        r'data:text/html',            # Data URLs
        r'vbscript:',                 # VBScript
        r'file://',                   # File URLs
        r'<iframe',                   # Iframes
        r'<object',                   # Objects
        r'<embed',                    # Embeds
    ]
    
    @classmethod
    def sanitize_html(cls, text):
        """Sanitize HTML content"""
        if not text:
            return text
            
        # Remove dangerous patterns
        for pattern in cls.DANGEROUS_PATTERNS:
            text = re.sub(pattern, '', text, flags=re.IGNORECASE | re.DOTALL)
        
        # HTML escape remaining content
        return html.escape(text)
    
    @classmethod
    def sanitize_code(cls, code, language='python'):
        """Sanitize code input for execution"""
        if not code:
            return code
        
        # Remove null bytes and control characters
        code = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]', '', code)
        
        # Limit code length
        max_length = getattr(settings, 'MAX_CODE_LENGTH', 10000)
        if len(code) > max_length:
            raise ValueError(f"Code exceeds maximum length of {max_length} characters")
        
        # Language-specific sanitization
        if language == 'python':
            return cls._sanitize_python_code(code)
        elif language == 'javascript':
            return cls._sanitize_javascript_code(code)
        elif language == 'sql':
            return cls._sanitize_sql_code(code)
        
        return code
    
    @classmethod
    def _sanitize_python_code(cls, code):
        """Python-specific code sanitization"""
        # Check for potentially dangerous imports/functions
        dangerous_patterns = [
            r'import\s+os',
            r'import\s+sys',
            r'import\s+subprocess',
            r'from\s+os\s+import',
            r'from\s+sys\s+import',
            r'from\s+subprocess\s+import',
            r'__import__',
            r'exec\s*\(',
            r'eval\s*\(',
            r'open\s*\(',
            r'file\s*\(',
        ]
        
        for pattern in dangerous_patterns:
            if re.search(pattern, code, re.IGNORECASE):
                raise ValueError(f"Code contains potentially dangerous operation: {pattern}")
        
        return code
    
    @classmethod
    def _sanitize_javascript_code(cls, code):
        """JavaScript-specific code sanitization"""
        dangerous_patterns = [
            r'require\s*\(',
            r'import\s+',
            r'eval\s*\(',
            r'Function\s*\(',
            r'setTimeout',
            r'setInterval',
            r'XMLHttpRequest',
            r'fetch\s*\(',
        ]
        
        for pattern in dangerous_patterns:
            if re.search(pattern, code, re.IGNORECASE):
                raise ValueError(f"Code contains potentially dangerous operation: {pattern}")
        
        return code
    
    @classmethod
    def _sanitize_sql_code(cls, code):
        """SQL-specific code sanitization"""
        # Allow only SELECT statements for now
        if not re.match(r'^\s*SELECT\s+', code.strip(), re.IGNORECASE):
            raise ValueError("Only SELECT statements are allowed")
        
        # Check for dangerous SQL operations
        dangerous_patterns = [
            r';.*(?:DROP|DELETE|UPDATE|INSERT|ALTER|CREATE|TRUNCATE)',
            r'UNION.*SELECT',
            r'--',  # SQL comments (potential for SQL injection)
            r'/\*.*\*/',  # Block comments
        ]
        
        for pattern in dangerous_patterns:
            if re.search(pattern, code, re.IGNORECASE | re.DOTALL):
                raise ValueError(f"SQL contains potentially dangerous operation")
        
        return code

def create_security_report():
    """Generate a security status report"""
    report = {
        'csrf_protection': 'django.middleware.csrf.CsrfViewMiddleware' in settings.MIDDLEWARE,
        'xframe_protection': 'django.middleware.clickjacking.XFrameOptionsMiddleware' in settings.MIDDLEWARE,
        'security_middleware': 'django.middleware.security.SecurityMiddleware' in settings.MIDDLEWARE,
        'debug_mode': settings.DEBUG,
        'secret_key_secure': not settings.SECRET_KEY.startswith('django-insecure-'),
        'allowed_hosts_configured': bool(settings.ALLOWED_HOSTS and settings.ALLOWED_HOSTS != ['*']),
    }
    
    return report

def get_security_recommendations():
    """Get security recommendations based on current configuration"""
    recommendations = []
    report = create_security_report()
    
    if not report['csrf_protection']:
        recommendations.append("Enable CSRF protection middleware")
    
    if not report['xframe_protection']:
        recommendations.append("Enable X-Frame-Options protection")
    
    if not report['security_middleware']:
        recommendations.append("Enable Django security middleware")
    
    if report['debug_mode']:
        recommendations.append("Set DEBUG=False for production")
    
    if not report['secret_key_secure']:
        recommendations.append("Generate a secure SECRET_KEY")
    
    if not report['allowed_hosts_configured']:
        recommendations.append("Configure ALLOWED_HOSTS properly")
    
    return recommendations