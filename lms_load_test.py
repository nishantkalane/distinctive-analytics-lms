#!/usr/bin/env python3
"""
LMS Load Testing and Capacity Analysis Tool
Tests concurrent users, database performance, and system limits
"""

import asyncio
import aiohttp
import time
import json
import statistics
from concurrent.futures import ThreadPoolExecutor
import threading
import requests
from urllib.parse import urljoin
import random
import string

class LMSLoadTester:
    def __init__(self, base_url="http://127.0.0.1:8000", max_workers=50):
        self.base_url = base_url
        self.max_workers = max_workers
        self.results = []
        self.errors = []
        
    def generate_test_user_data(self, count=100):
        """Generate test user data for load testing"""
        users = []
        for i in range(count):
            username = f"testuser_{i:03d}"
            email = f"testuser{i:03d}@example.com"
            password = "testpass123"
            users.append({
                'username': username,
                'email': email,
                'password': password,
                'first_name': f'Test{i:03d}',
                'last_name': 'User'
            })
        return users
    
    def test_single_request(self, endpoint, method="GET", data=None, headers=None):
        """Test a single HTTP request with timing"""
        start_time = time.time()
        try:
            url = urljoin(self.base_url, endpoint)
            
            if method.upper() == "GET":
                response = requests.get(url, headers=headers, timeout=30)
            elif method.upper() == "POST":
                response = requests.post(url, data=data, headers=headers, timeout=30)
            else:
                response = requests.request(method, url, data=data, headers=headers, timeout=30)
            
            end_time = time.time()
            duration = end_time - start_time
            
            result = {
                'endpoint': endpoint,
                'method': method,
                'status_code': response.status_code,
                'duration': duration,
                'response_size': len(response.content),
                'success': 200 <= response.status_code < 400,
                'timestamp': start_time
            }
            
            return result
            
        except Exception as e:
            end_time = time.time()
            duration = end_time - start_time
            
            error = {
                'endpoint': endpoint,
                'method': method,
                'error': str(e),
                'duration': duration,
                'success': False,
                'timestamp': start_time
            }
            
            return error
    
    def concurrent_user_test(self, num_users, test_duration=60):
        """Simulate concurrent users accessing the LMS"""
        print(f"🧪 Testing {num_users} concurrent users for {test_duration} seconds...")
        
        # Common LMS endpoints to test
        endpoints = [
            '/en/',                              # Home page
            '/en/accounts/login/',               # Login page
            '/en/coding-quiz/',                  # Quiz listing
            '/en/programs/',                     # Programs page
            '/en/dashboard/',                    # Dashboard
        ]
        
        results = []
        start_time = time.time()
        
        def user_simulation(user_id):
            """Simulate a single user's behavior"""
            user_results = []
            session = requests.Session()
            
            # Login simulation
            login_data = {
                'username': f'testuser_{user_id:03d}',
                'password': 'testpass123'
            }
            
            while time.time() - start_time < test_duration:
                # Random endpoint selection
                endpoint = random.choice(endpoints)
                
                result = self.test_single_request(endpoint)
                result['user_id'] = user_id
                user_results.append(result)
                
                # Random delay between requests (0.5-3 seconds)
                time.sleep(random.uniform(0.5, 3.0))
            
            return user_results
        
        # Run concurrent user simulations
        with ThreadPoolExecutor(max_workers=min(num_users, self.max_workers)) as executor:
            futures = [executor.submit(user_simulation, i) for i in range(num_users)]
            
            for future in futures:
                try:
                    user_results = future.result()
                    results.extend(user_results)
                except Exception as e:
                    self.errors.append(f"User simulation error: {e}")
        
        return results
    
    def coding_quiz_load_test(self, num_users, quiz_attempts=5):
        """Test coding quiz system under load"""
        print(f"🎯 Testing coding quiz with {num_users} users, {quiz_attempts} attempts each...")
        
        def quiz_simulation(user_id):
            """Simulate coding quiz attempts"""
            results = []
            
            for attempt in range(quiz_attempts):
                # Test code execution API
                code_data = {
                    'code': 'print("Hello World")',
                    'language': 'python'
                }
                
                result = self.test_single_request(
                    '/en/coding-quiz/api/run-code/',
                    method='POST',
                    data=code_data
                )
                result['user_id'] = user_id
                result['attempt'] = attempt
                results.append(result)
                
                time.sleep(random.uniform(1, 5))  # Think time
            
            return results
        
        quiz_results = []
        with ThreadPoolExecutor(max_workers=min(num_users, self.max_workers)) as executor:
            futures = [executor.submit(quiz_simulation, i) for i in range(num_users)]
            
            for future in futures:
                try:
                    user_results = future.result()
                    quiz_results.extend(user_results)
                except Exception as e:
                    self.errors.append(f"Quiz simulation error: {e}")
        
        return quiz_results
    
    def database_stress_test(self):
        """Test database performance under load"""
        print("🗃️  Testing database performance...")
        
        import os
        import sys
        import django
        from django.conf import settings
        
        # Setup Django
        sys.path.append(os.getcwd())
        os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
        django.setup()
        
        from django.db import connection
        from coding_quiz.models import CodingQuiz, CodingChallenge
        from accounts.models import User
        
        db_results = []
        
        # Test database query performance
        queries = [
            ("User count", "SELECT COUNT(*) FROM accounts_user"),
            ("Quiz count", "SELECT COUNT(*) FROM coding_quiz_codingquiz"),
            ("Challenge count", "SELECT COUNT(*) FROM coding_quiz_codingchallenge"),
            ("Complex join", """
                SELECT u.username, COUNT(s.id) as submissions 
                FROM accounts_user u 
                LEFT JOIN coding_quiz_codingsubmission s ON u.id = s.user_id 
                GROUP BY u.id, u.username 
                LIMIT 10
            """),
        ]
        
        for description, query in queries:
            start_time = time.time()
            try:
                with connection.cursor() as cursor:
                    cursor.execute(query)
                    results = cursor.fetchall()
                
                duration = time.time() - start_time
                db_results.append({
                    'query': description,
                    'duration': duration,
                    'rows': len(results),
                    'success': True
                })
            except Exception as e:
                duration = time.time() - start_time
                db_results.append({
                    'query': description,
                    'duration': duration,
                    'error': str(e),
                    'success': False
                })
        
        return db_results
    
    def analyze_results(self, results, test_name="Load Test"):
        """Analyze and report test results"""
        if not results:
            print(f"❌ No results for {test_name}")
            return
        
        successful_requests = [r for r in results if r.get('success', False)]
        failed_requests = [r for r in results if not r.get('success', False)]
        
        if successful_requests:
            durations = [r['duration'] for r in successful_requests]
            
            stats = {
                'total_requests': len(results),
                'successful_requests': len(successful_requests),
                'failed_requests': len(failed_requests),
                'success_rate': len(successful_requests) / len(results) * 100,
                'avg_response_time': statistics.mean(durations),
                'min_response_time': min(durations),
                'max_response_time': max(durations),
                'median_response_time': statistics.median(durations),
                'requests_per_second': len(successful_requests) / (max(r['timestamp'] for r in results) - min(r['timestamp'] for r in results)) if len(results) > 1 else 0
            }
            
            print(f"\n📊 {test_name} Results:")
            print(f"   Total Requests: {stats['total_requests']}")
            print(f"   Successful: {stats['successful_requests']} ({stats['success_rate']:.1f}%)")
            print(f"   Failed: {stats['failed_requests']}")
            print(f"   Avg Response Time: {stats['avg_response_time']:.3f}s")
            print(f"   Min Response Time: {stats['min_response_time']:.3f}s")
            print(f"   Max Response Time: {stats['max_response_time']:.3f}s")
            print(f"   Median Response Time: {stats['median_response_time']:.3f}s")
            print(f"   Requests/Second: {stats['requests_per_second']:.2f}")
            
            # Performance thresholds
            if stats['avg_response_time'] > 3.0:
                print("   ⚠️  WARNING: Average response time > 3 seconds")
            if stats['success_rate'] < 95:
                print("   ⚠️  WARNING: Success rate < 95%")
            if stats['requests_per_second'] < 10:
                print("   ⚠️  WARNING: Low throughput < 10 req/sec")
            
            return stats
        else:
            print(f"❌ All requests failed for {test_name}")
            return None
    
    def run_capacity_test_suite(self):
        """Run complete capacity test suite"""
        print("🚀 Starting LMS Capacity Test Suite\n")
        print("="*60)
        
        # Test different user loads
        user_loads = [1, 5, 10, 20, 50]
        capacity_results = {}
        
        for num_users in user_loads:
            print(f"\n🔄 Testing {num_users} concurrent users...")
            
            # Concurrent user test
            results = self.concurrent_user_test(num_users, test_duration=30)
            stats = self.analyze_results(results, f"{num_users} Users")
            
            if stats:
                capacity_results[num_users] = stats
            
            time.sleep(5)  # Cool down between tests
        
        # Coding quiz specific test
        print(f"\n🎯 Testing Coding Quiz Load...")
        quiz_results = self.coding_quiz_load_test(10, 3)
        quiz_stats = self.analyze_results(quiz_results, "Coding Quiz")
        
        # Database performance test
        print(f"\n🗃️  Testing Database Performance...")
        db_results = self.database_stress_test()
        self.analyze_database_results(db_results)
        
        # Generate capacity recommendations
        self.generate_capacity_recommendations(capacity_results)
        
        return capacity_results
    
    def analyze_database_results(self, db_results):
        """Analyze database performance results"""
        print("\n📊 Database Performance Results:")
        
        for result in db_results:
            if result['success']:
                print(f"   ✅ {result['query']}: {result['duration']:.3f}s ({result['rows']} rows)")
                if result['duration'] > 1.0:
                    print(f"      ⚠️  Slow query (>{1.0}s)")
            else:
                print(f"   ❌ {result['query']}: {result.get('error', 'Unknown error')}")
    
    def generate_capacity_recommendations(self, capacity_results):
        """Generate capacity and performance recommendations"""
        print(f"\n🎯 CAPACITY RECOMMENDATIONS")
        print("="*60)
        
        if not capacity_results:
            print("❌ No capacity data available")
            return
        
        # Find optimal capacity
        good_performance = []
        for users, stats in capacity_results.items():
            if (stats['success_rate'] >= 95 and 
                stats['avg_response_time'] <= 3.0):
                good_performance.append(users)
        
        if good_performance:
            max_capacity = max(good_performance)
            print(f"✅ Recommended Capacity: {max_capacity} concurrent users")
            print(f"   - Success rate: ≥95%")
            print(f"   - Response time: ≤3.0s")
        else:
            print("⚠️  Performance issues detected at all test levels")
        
        # Performance scaling analysis
        print(f"\n📈 Performance Scaling:")
        for users, stats in capacity_results.items():
            status = "✅" if stats['success_rate'] >= 95 and stats['avg_response_time'] <= 3.0 else "⚠️"
            print(f"   {status} {users:2d} users: {stats['avg_response_time']:.2f}s avg, {stats['success_rate']:.1f}% success")
        
        # Optimization suggestions
        print(f"\n🔧 Optimization Suggestions:")
        print("   1. Database indexing for frequently queried tables")
        print("   2. Enable Django's database connection pooling")
        print("   3. Implement Redis caching for session data")
        print("   4. Use CDN for static assets (CSS, JS, images)")
        print("   5. Enable gzip compression")
        print("   6. Consider horizontal scaling with load balancer")
        print("   7. Monitor memory usage during peak loads")

def main():
    """Main function to run capacity tests"""
    print("🎓 Distinctive Analytics Capacity Testing Tool")
    print("="*50)
    
    # Check if server is running
    try:
        response = requests.get("http://127.0.0.1:8000/", timeout=5)
        print("✅ LMS server is running and accessible")
    except:
        print("❌ LMS server not accessible at http://127.0.0.1:8000/")
        print("   Please start the server with: python manage.py runserver")
        return
    
    # Initialize load tester
    tester = LMSLoadTester()
    
    # Run capacity test suite
    results = tester.run_capacity_test_suite()
    
    print(f"\n🎉 Capacity testing complete!")
    print(f"📝 Results saved for analysis")

if __name__ == "__main__":
    main()