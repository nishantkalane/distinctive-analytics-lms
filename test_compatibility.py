#!/usr/bin/env python3
"""
Test the fixed SafeCodeExecutor with old format test cases
"""

import os
import sys
import django
from django.conf import settings

# Add the project directory to Python path
sys.path.append(os.path.dirname(__file__))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from coding_quiz.utils import SafeCodeExecutor

def test_backward_compatibility():
    print("=== Testing Backward Compatibility ===\n")
    
    executor = SafeCodeExecutor()
    
    # Test old format test case
    old_format_test = [
        {'input': '', 'output': 'Hello, World!'}
    ]
    
    print("1. Testing old format test case...")
    print(f"   Test case: {old_format_test[0]}")
    
    # Test code that should match
    test_code = 'print("Hello, World!")'
    print(f"   Test code: {test_code}")
    
    result = executor.execute_multiple_test_cases(test_code, old_format_test, 'python')
    
    print(f"   Result: {'✅ SUCCESS' if result['success'] else '❌ FAILED'}")
    print(f"   Score: {result['total_score']}/{result['max_score']}")
    print(f"   Tests passed: {result['passed_cases']}/{result['total_cases']}")
    
    if result['test_results']:
        for i, test_result in enumerate(result['test_results']):
            status = '✅ PASS' if test_result['passed'] else '❌ FAIL'
            print(f"     Test {i+1}: {status}")
            print(f"       Expected: {repr(test_result['expected_output'])}")
            print(f"       Actual: {repr(test_result['actual_output'])}")
            if test_result.get('error'):
                print(f"       Error: {test_result['error']}")
    
    # Test new format test case
    print("\n2. Testing new format test case...")
    new_format_test = [
        {'input': '', 'expected_output': 'Hello, World!\n', 'points': 10, 'is_hidden': False}
    ]
    
    print(f"   Test case: {new_format_test[0]}")
    
    result2 = executor.execute_multiple_test_cases(test_code, new_format_test, 'python')
    
    print(f"   Result: {'✅ SUCCESS' if result2['success'] else '❌ FAILED'}")
    print(f"   Score: {result2['total_score']}/{result2['max_score']}")
    print(f"   Tests passed: {result2['passed_cases']}/{result2['total_cases']}")

if __name__ == "__main__":
    test_backward_compatibility()