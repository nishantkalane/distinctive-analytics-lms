#!/usr/bin/env python
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from coding_quiz.utils import SafeCodeExecutor

def test_utils():
    print("Testing SafeCodeExecutor...")
    
    # Test Python execution
    executor = SafeCodeExecutor()
    result = executor.execute_python_code('print("Hello World")')
    print(f"Python execution success: {result['success']}")
    print(f"Output: {result['output']}")
    
    # Test multiple test cases
    test_cases = [
        {
            'input': '',
            'expected_output': 'Hello World\n',
            'is_hidden': False,
            'points': 10,
            'description': 'Basic print test'
        }
    ]
    
    multi_result = executor.execute_multiple_test_cases('print("Hello World")', test_cases, 'python')
    print(f"Multi-test success: {multi_result['success']}")
    print(f"Score: {multi_result['total_score']}/{multi_result['max_score']}")
    
    print("All tests completed!")

if __name__ == '__main__':
    test_utils()