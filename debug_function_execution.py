#!/usr/bin/env python3

import sys
import io

def test_function_execution():
    print("Testing function execution...")
    
    # Test 1: Simple function
    code1 = '''def greet(name): 
    return f"Hi {name}"
print(greet("Python"))'''
    
    print("Code to execute:")
    print(code1)
    print()
    
    old_stdout = sys.stdout
    sys.stdout = captured = io.StringIO()
    
    try:
        exec(code1, {}, {})
        output = captured.getvalue()
        sys.stdout = old_stdout
        print(f"Captured output: [{output}]")
        print(f"Output length: {len(output)}")
        print(f"Success: {len(output) > 0}")
    except Exception as e:
        sys.stdout = old_stdout
        print(f"Error: {e}")

if __name__ == '__main__':
    test_function_execution()