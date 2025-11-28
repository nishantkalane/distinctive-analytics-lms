#!/usr/bin/env python3
"""
System Resource Monitor for LMS Capacity
Checks CPU, memory, and disk usage to determine system limits
"""

import psutil
import time
import statistics

class SystemCapacityMonitor:
    def __init__(self):
        self.baseline_stats = self.get_system_stats()
    
    def get_system_stats(self):
        """Get current system statistics"""
        return {
            'cpu_percent': psutil.cpu_percent(interval=1),
            'memory_percent': psutil.virtual_memory().percent,
            'memory_available_gb': psutil.virtual_memory().available / (1024**3),
            'disk_percent': psutil.disk_usage('.').percent,
            'disk_free_gb': psutil.disk_usage('.').free / (1024**3),
            'process_count': len(psutil.pids()),
        }
    
    def monitor_system_during_load(self, duration=30):
        """Monitor system resources during load"""
        print(f"📊 Monitoring system resources for {duration} seconds...")
        
        stats_history = []
        start_time = time.time()
        
        while time.time() - start_time < duration:
            stats = self.get_system_stats()
            stats['timestamp'] = time.time()
            stats_history.append(stats)
            time.sleep(2)  # Check every 2 seconds
        
        return stats_history
    
    def analyze_system_capacity(self):
        """Analyze system capacity for LMS hosting"""
        print("🖥️  SYSTEM CAPACITY ANALYSIS")
        print("="*50)
        
        # Get current stats
        current = self.get_system_stats()
        
        print(f"📈 Current System Status:")
        print(f"   CPU Usage: {current['cpu_percent']:.1f}%")
        print(f"   Memory Usage: {current['memory_percent']:.1f}% ({current['memory_available_gb']:.1f} GB available)")
        print(f"   Disk Usage: {current['disk_percent']:.1f}% ({current['disk_free_gb']:.1f} GB free)")
        print(f"   Active Processes: {current['process_count']}")
        
        # Calculate estimated capacity
        estimated_capacity = self.estimate_user_capacity(current)
        
        print(f"\n🎯 ESTIMATED USER CAPACITY:")
        print(f"   Based on current system resources:")
        
        if estimated_capacity['memory_limit']:
            print(f"   • Memory-limited: ~{estimated_capacity['memory_limit']} concurrent users")
        
        if estimated_capacity['cpu_limit']:
            print(f"   • CPU-limited: ~{estimated_capacity['cpu_limit']} concurrent users")
        
        overall_limit = min(filter(None, [
            estimated_capacity['memory_limit'],
            estimated_capacity['cpu_limit'],
            20  # Conservative SQLite limit
        ]))
        
        print(f"   • Overall estimate: ~{overall_limit} concurrent users")
        
        # System recommendations
        self.generate_system_recommendations(current, overall_limit)
        
        return overall_limit
    
    def estimate_user_capacity(self, stats):
        """Estimate user capacity based on system resources"""
        # Conservative estimates for Django LMS
        estimates = {}
        
        # Memory estimation (assuming 50MB per active user session)
        available_memory_mb = stats['memory_available_gb'] * 1024
        memory_per_user_mb = 50  # Conservative estimate
        estimates['memory_limit'] = int(available_memory_mb / memory_per_user_mb)
        
        # CPU estimation (assuming each user uses ~2% CPU during active use)
        available_cpu = 100 - stats['cpu_percent'] - 20  # Keep 20% buffer
        cpu_per_user = 2  # Conservative estimate
        if available_cpu > 0:
            estimates['cpu_limit'] = int(available_cpu / cpu_per_user)
        else:
            estimates['cpu_limit'] = 0
        
        return estimates
    
    def generate_system_recommendations(self, stats, capacity):
        """Generate system optimization recommendations"""
        print(f"\n🔧 SYSTEM OPTIMIZATION RECOMMENDATIONS:")
        
        # Memory recommendations
        if stats['memory_percent'] > 80:
            print("   ⚠️  HIGH MEMORY USAGE:")
            print("     • Consider adding more RAM")
            print("     • Enable swap file if not present")
            print("     • Use memory profiling to identify leaks")
        elif stats['memory_available_gb'] < 2:
            print("   ⚠️  LIMITED MEMORY:")
            print("     • Minimum 4GB RAM recommended for production")
            print("     • Consider upgrading system memory")
        else:
            print("   ✅ Memory usage looks good")
        
        # CPU recommendations
        if stats['cpu_percent'] > 70:
            print("   ⚠️  HIGH CPU USAGE:")
            print("     • Close unnecessary applications")
            print("     • Consider multi-core optimization")
            print("     • Use production WSGI server (Gunicorn)")
        else:
            print("   ✅ CPU usage looks good")
        
        # Disk recommendations
        if stats['disk_percent'] > 90:
            print("   ⚠️  LOW DISK SPACE:")
            print("     • Clean up temporary files")
            print("     • Move media files to external storage")
        elif stats['disk_free_gb'] < 5:
            print("   ⚠️  LIMITED DISK SPACE:")
            print("     • Ensure at least 10GB free for logs and uploads")
        else:
            print("   ✅ Disk space looks good")
        
        # Capacity-based recommendations
        if capacity < 5:
            print(f"\n   🔴 LOW CAPACITY SYSTEM (<5 users):")
            print("     • Upgrade hardware for production use")
            print("     • Consider cloud hosting (AWS, DigitalOcean)")
        elif capacity < 15:
            print(f"\n   🟡 MODERATE CAPACITY (5-15 users):")
            print("     • Good for small classes or pilot programs")
            print("     • Monitor performance during peak usage")
        else:
            print(f"\n   🟢 GOOD CAPACITY (15+ users):")
            print("     • System ready for moderate production loads")
            print("     • Consider load balancing for higher capacity")
    
    def run_comprehensive_check(self):
        """Run comprehensive system capacity check"""
        print("🎓 Distinctive Analytics System Capacity Analysis")
        print("="*50)
        
        # System specifications
        print("🖥️  System Specifications:")
        print(f"   CPU Cores: {psutil.cpu_count()} physical, {psutil.cpu_count(logical=False)} logical")
        print(f"   Total Memory: {psutil.virtual_memory().total / (1024**3):.1f} GB")
        print(f"   Total Disk: {psutil.disk_usage('.').total / (1024**3):.1f} GB")
        print()
        
        # Capacity analysis
        estimated_capacity = self.analyze_system_capacity()
        
        return estimated_capacity

def main():
    """Run system capacity analysis"""
    try:
        monitor = SystemCapacityMonitor()
        capacity = monitor.run_comprehensive_check()
        
        print(f"\n🎉 System analysis complete!")
        print(f"📋 Your system can handle approximately {capacity} concurrent users.")
        
    except Exception as e:
        print(f"❌ System analysis failed: {e}")
        print("   Make sure psutil is installed: pip install psutil")

if __name__ == "__main__":
    main()