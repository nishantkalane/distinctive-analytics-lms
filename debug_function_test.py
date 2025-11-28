#!/usr/bin/env python3

import os, sys, django
sys.path.append('.')
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from coding_quiz.utils import SafeCodeExecutor

executor = SafeCodeExecutor()
code = 'def greet(name): return f"Hi {name}"; print(greet("Python"))'
result = executor.execute_python_code(code, '')

print('Code:', code)
print('Success:', result['success'])
print('Output:', repr(result['output']))
print('Error:', result.get('error', 'None'))
print('Expected: Hi Python')
print('Contains expected:', 'Hi Python' in result['output'] if result['output'] else False)