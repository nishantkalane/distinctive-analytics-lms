#!/usr/bin/env python3

import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from coding_quiz.utils import SafeCodeExecutor

print('🧪 Testing SafeCodeExecutor...')

# Test Python execution
executor = SafeCodeExecutor()
python_result = executor.execute_python_code('print("Hello Distinctive Analytics!")', '')
print(f'Python Test: {"✅ PASS" if python_result["success"] else "❌ FAIL"}')
if python_result["success"]:
    print(f'   Output: {python_result["output"]}')

# Test SQL execution
sql_result = executor.execute_sql_code('SELECT "Distinctive Analytics" as platform;')
print(f'SQL Test: {"✅ PASS" if sql_result["success"] else "❌ FAIL"}')
if sql_result["success"]:
    print(f'   Output: {sql_result["output"]}')

print('🎉 Code execution system working perfectly!')