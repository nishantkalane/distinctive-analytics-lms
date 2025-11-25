"""
Safety System Logging
=====================

Comprehensive logging system for security events and system operations.
"""

import json
import logging
from datetime import datetime
from pathlib import Path

class SafetyLogger:
    """Logger for safety system events"""
    
    def __init__(self, config):
        self.config = config
        self.log_file = config.log_file
        self.setup_logging()
    
    def setup_logging(self):
        """Setup logging configuration"""
        # Create logger
        self.logger = logging.getLogger('safety_system')
        self.logger.setLevel(logging.INFO)
        
        # Clear existing handlers
        self.logger.handlers.clear()
        
        # File handler
        file_handler = logging.FileHandler(self.log_file)
        file_handler.setLevel(logging.INFO)
        
        # Console handler
        console_handler = logging.StreamHandler()
        console_handler.setLevel(logging.WARNING)
        
        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        # Add handlers
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
    
    def log_event(self, event_type, status, details, user_id=None):
        """Log safety system event"""
        event_data = {
            'timestamp': datetime.now().isoformat(),
            'event_type': event_type,
            'status': status,
            'details': details,
            'user_id': user_id or 'system'
        }
        
        # Log to file
        log_message = f"{event_type.upper()} - {status} - {details} - User: {event_data['user_id']}"
        
        if status == 'SUCCESS':
            self.logger.info(log_message)
        elif status == 'FAILED' or status == 'BLOCKED':
            self.logger.warning(log_message)
        elif status == 'EMERGENCY':
            self.logger.critical(log_message)
        else:
            self.logger.info(log_message)
        
        # Store structured log
        self._store_event(event_data)
    
    def _store_event(self, event_data):
        """Store event in structured format"""
        structured_log_file = self.config.safety_dir / 'events.jsonl'
        
        try:
            with open(structured_log_file, 'a') as f:
                f.write(json.dumps(event_data) + '\n')
        except Exception as e:
            self.logger.error(f"Failed to store structured event: {e}")
    
    def get_recent_events(self, limit=50, event_type=None):
        """Get recent events from log"""
        structured_log_file = self.config.safety_dir / 'events.jsonl'
        
        if not structured_log_file.exists():
            return []
        
        events = []
        try:
            with open(structured_log_file, 'r') as f:
                lines = f.readlines()
                
            # Get last 'limit' lines
            recent_lines = lines[-limit:]
            
            for line in reversed(recent_lines):
                try:
                    event = json.loads(line.strip())
                    if event_type is None or event.get('event_type') == event_type:
                        events.append(event)
                except:
                    continue
                    
        except Exception as e:
            self.logger.error(f"Failed to read events: {e}")
        
        return events[:limit]
    
    def get_event_summary(self, hours=24):
        """Get event summary for specified time period"""
        events = self.get_recent_events(limit=1000)
        
        # Filter by time period
        cutoff_time = datetime.now().timestamp() - (hours * 3600)
        recent_events = []
        
        for event in events:
            try:
                event_time = datetime.fromisoformat(event['timestamp']).timestamp()
                if event_time >= cutoff_time:
                    recent_events.append(event)
            except:
                continue
        
        # Summarize events
        summary = {
            'total_events': len(recent_events),
            'by_type': {},
            'by_status': {},
            'authentication_failures': 0,
            'maintenance_activations': 0,
            'emergency_activations': 0
        }
        
        for event in recent_events:
            event_type = event.get('event_type', 'unknown')
            status = event.get('status', 'unknown')
            
            # Count by type
            summary['by_type'][event_type] = summary['by_type'].get(event_type, 0) + 1
            
            # Count by status
            summary['by_status'][status] = summary['by_status'].get(status, 0) + 1
            
            # Special counters
            if event_type == 'authentication' and status == 'FAILED':
                summary['authentication_failures'] += 1
            elif event_type == 'maintenance_enable':
                summary['maintenance_activations'] += 1
            elif event_type == 'emergency_enable':
                summary['emergency_activations'] += 1
        
        return summary