#!/usr/bin/env python
import os
import sys
import django

# Add the project root to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Set up Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from coding_quiz.utils import SafeCodeExecutor

def test_code_executor():
    executor = SafeCodeExecutor()
    
    # Test 1: Simple print
    print("=== Test 1: Simple Print ===")
    result = executor.execute_python_code('print("Hello World")')
    print(f"Output: {repr(result['output'])}")
    print(f"Success: {result['success']}")
    print(f"Error: {result['error']}")
    
    # Test 2: Math calculation
    print("\n=== Test 2: Math Calculation ===")
    result = executor.execute_python_code('print(5 + 3)')
    print(f"Output: {repr(result['output'])}")
    print(f"Success: {result['success']}")
    
    # Test 3: Forbidden operation
    print("\n=== Test 3: Forbidden Operation ===")
    result = executor.execute_python_code('import os; os.system("dir")')
    print(f"Output: {repr(result['output'])}")
    print(f"Success: {result['success']}")
    print(f"Error: {result['error']}")
    
    print("\n=== All Tests Complete ===")

if __name__ == "__main__":
    test_code_executor()
