#!/usr/bin/env python3

import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from coding_quiz.utils import SafeCodeExecutor

def test_debug():
    executor = SafeCodeExecutor()
    
    # Test simple function
    code = '''def greet(name):
    return f"Hi {name}"
print(greet("Python"))'''
    
    print("Testing with SafeCodeExecutor:")
    print("Code:")
    print(code)
    print()
    
    result = executor.execute_python_code(code, '')
    print(f"Success: {result['success']}")
    print(f"Output: [{result['output']}]")
    print(f"Error: {result['error']}")
    print(f"Output length: {len(result['output'])}")

if __name__ == '__main__':
    test_debug()