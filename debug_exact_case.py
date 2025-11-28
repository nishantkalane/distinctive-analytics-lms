#!/usr/bin/env python3

import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from coding_quiz.utils import SafeCodeExecutor

def test_exact_failing_case():
    executor = SafeCodeExecutor()
    
    # This was the exact test case that failed
    code = 'def greet(name): return f"Hi {name}"; print(greet("Python"))'
    expected = 'Hi Python'
    
    print("Testing exact failing case:")
    print(f"Code: {code}")
    print(f"Expected: {expected}")
    print()
    
    result = executor.execute_python_code(code, '')
    print(f"Success: {result['success']}")
    print(f"Output: [{result['output']}]")
    print(f"Output repr: {repr(result['output'])}")
    print(f"Error: {result['error']}")
    print(f"Contains expected: {expected in result['output'] if result['output'] else False}")
    
    # Let's also test the working version
    print("\n" + "="*50)
    print("Testing multiline version:")
    
    multiline_code = '''def greet(name):
    return f"Hi {name}"
print(greet("Python"))'''
    
    result2 = executor.execute_python_code(multiline_code, '')
    print(f"Success: {result2['success']}")
    print(f"Output: [{result2['output']}]")
    print(f"Contains expected: {expected in result2['output'] if result2['output'] else False}")

if __name__ == '__main__':
    test_exact_failing_case()