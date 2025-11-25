from django import template
from datetime import timedelta

register = template.Library()

@register.filter
def time_difference(start_time, end_time):
    """Calculate time difference between start and end times"""
    if not start_time or not end_time:
        return '-'
    
    diff = end_time - start_time
    total_seconds = int(diff.total_seconds())
    
    if total_seconds < 60:
        return f"{total_seconds}s"
    elif total_seconds < 3600:
        minutes = total_seconds // 60
        seconds = total_seconds % 60
        return f"{minutes}m {seconds}s"
    else:
        hours = total_seconds // 3600
        minutes = (total_seconds % 3600) // 60
        return f"{hours}h {minutes}m"