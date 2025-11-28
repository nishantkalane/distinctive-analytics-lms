#!/usr/bin/env python3
"""
Quick LMS Capacity Check
Simple test to determine how many concurrent users your LMS can handle
"""

import requests
import threading
import time
import statistics
from concurrent.futures import ThreadPoolExecutor
import sys

class QuickCapacityTest:
    def __init__(self, base_url="http://127.0.0.1:8000"):
        self.base_url = base_url
        self.results = []
        self.lock = threading.Lock()
    
    def single_user_test(self, user_id, test_duration=30):
        """Simulate a single user browsing the LMS"""
        endpoints = [
            '/en/',
            '/en/coding-quiz/',
            '/en/programs/',
            '/accounts/login/',
        ]
        
        user_results = []
        start_time = time.time()
        
        while time.time() - start_time < test_duration:
            for endpoint in endpoints:
                try:
                    request_start = time.time()
                    response = requests.get(f"{self.base_url}{endpoint}", timeout=10)
                    request_duration = time.time() - request_start
                    
                    result = {
                        'user_id': user_id,
                        'endpoint': endpoint,
                        'status_code': response.status_code,
                        'duration': request_duration,
                        'success': 200 <= response.status_code < 400,
                        'timestamp': request_start
                    }
                    
                    with self.lock:
                        user_results.append(result)
                    
                    # Small delay between requests
                    time.sleep(0.5)
                    
                except Exception as e:
                    result = {
                        'user_id': user_id,
                        'endpoint': endpoint,
                        'error': str(e),
                        'success': False,
                        'timestamp': time.time()
                    }
                    
                    with self.lock:
                        user_results.append(result)
        
        return user_results
    
    def test_concurrent_users(self, num_users):
        """Test specific number of concurrent users"""
        print(f"Testing {num_users} concurrent users...")
        
        all_results = []
        start_time = time.time()
        
        with ThreadPoolExecutor(max_workers=num_users) as executor:
            futures = [executor.submit(self.single_user_test, i) for i in range(num_users)]
            
            for future in futures:
                try:
                    user_results = future.result()
                    all_results.extend(user_results)
                except Exception as e:
                    print(f"User simulation failed: {e}")
        
        end_time = time.time()
        
        # Analyze results
        successful = [r for r in all_results if r.get('success', False)]
        failed = [r for r in all_results if not r.get('success', False)]
        
        if successful:
            durations = [r['duration'] for r in successful]
            
            stats = {
                'users': num_users,
                'total_requests': len(all_results),
                'successful': len(successful),
                'failed': len(failed),
                'success_rate': len(successful) / len(all_results) * 100 if all_results else 0,
                'avg_response_time': statistics.mean(durations),
                'max_response_time': max(durations),
                'min_response_time': min(durations),
                'test_duration': end_time - start_time
            }
            
            return stats
        else:
            return {
                'users': num_users,
                'total_requests': len(all_results),
                'successful': 0,
                'failed': len(failed),
                'success_rate': 0,
                'error': 'All requests failed'
            }
    
    def find_capacity_limit(self):
        """Find the maximum number of concurrent users"""
        print("🔍 Finding LMS capacity limit...\n")
        
        # Test increasing numbers of users
        user_counts = [1, 2, 5, 10, 15, 20, 25, 30]
        results = {}
        
        for users in user_counts:
            print(f"Testing {users} users... ", end="", flush=True)
            
            stats = self.test_concurrent_users(users)
            results[users] = stats
            
            # Print quick result
            if stats.get('success_rate', 0) >= 90:
                print(f"✅ {stats['success_rate']:.1f}% success, {stats['avg_response_time']:.2f}s avg")
            else:
                print(f"❌ {stats['success_rate']:.1f}% success, performance degraded")
                break
            
            # Stop if performance is too poor
            if (stats.get('success_rate', 0) < 90 or 
                stats.get('avg_response_time', 0) > 5.0):
                break
        
        return results
    
    def display_results(self, results):
        """Display capacity test results"""
        print(f"\n{'='*60}")
        print("📊 LMS CAPACITY TEST RESULTS")
        print(f"{'='*60}")
        
        print(f"{'Users':<8} {'Success Rate':<12} {'Avg Time':<10} {'Max Time':<10} {'Status'}")
        print("-" * 60)
        
        max_good_users = 0
        
        for users, stats in results.items():
            success_rate = stats.get('success_rate', 0)
            avg_time = stats.get('avg_response_time', 0)
            max_time = stats.get('max_response_time', 0)
            
            if success_rate >= 90 and avg_time <= 3.0:
                status = "✅ Good"
                max_good_users = users
            elif success_rate >= 80:
                status = "⚠️  Degraded"
            else:
                status = "❌ Poor"
            
            print(f"{users:<8} {success_rate:<11.1f}% {avg_time:<9.2f}s {max_time:<9.2f}s {status}")
        
        print(f"\n🎯 CAPACITY RECOMMENDATIONS:")
        print(f"   • Recommended max concurrent users: {max_good_users}")
        print(f"   • For peak loads, consider: {max_good_users * 2} users (with load balancing)")
        
        if max_good_users < 10:
            print(f"\n⚠️  LOW CAPACITY DETECTED:")
            print(f"   • Consider optimizing database queries")
            print(f"   • Enable caching (Redis/Memcached)")
            print(f"   • Use a production WSGI server (Gunicorn/uWSGI)")
        elif max_good_users >= 20:
            print(f"\n✅ GOOD CAPACITY:")
            print(f"   • Your LMS can handle moderate loads")
            print(f"   • Ready for small to medium class sizes")
        
        return max_good_users

def main():
    """Run quick capacity test"""
    print("🎓 Distinctive Analytics Quick Capacity Test")
    print("="*50)
    
    # Check if server is running
    try:
        response = requests.get("http://127.0.0.1:8000/", timeout=5)
        print("✅ Server is accessible")
    except Exception as e:
        print("❌ Cannot connect to LMS server!")
        print("   Make sure the server is running: python manage.py runserver")
        return
    
    # Run capacity test
    tester = QuickCapacityTest()
    results = tester.find_capacity_limit()
    max_users = tester.display_results(results)
    
    print(f"\n🎉 Capacity test complete!")
    print(f"📋 Your LMS can handle approximately {max_users} concurrent users seamlessly.")

if __name__ == "__main__":
    main()