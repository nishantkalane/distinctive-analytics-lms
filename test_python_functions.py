#!/usr/bin/env python3

import os, django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from coding_quiz.utils import SafeCodeExecutor

def test_all_python_functions():
    """Test various Python function scenarios"""
    executor = SafeCodeExecutor()
    
    test_cases = [
        {
            'name': 'Single-line function definition with print',
            'code': 'def greet(name): return f"Hi {name}"; print(greet("Python"))',
            'expected': 'Hi Python'
        },
        {
            'name': 'Function with calculation',
            'code': 'def square(x): return x * x; print(square(5))',
            'expected': '25'
        },
        {
            'name': 'Multiple function calls',
            'code': 'def add(a, b): return a + b; print(add(3, 4)); print(add(10, 20))',
            'expected': ['7', '30']
        },
        {
            'name': 'Function with string manipulation',
            'code': 'def upper_name(name): return name.upper(); print(upper_name("distinctive analytics"))',
            'expected': 'DISTINCTIVE ANALYTICS'
        },
        {
            'name': 'Function with list processing',
            'code': 'def sum_list(lst): return sum(lst); print(sum_list([1, 2, 3, 4]))',
            'expected': '10'
        }
    ]
    
    print("🧪 === PYTHON FUNCTION EXECUTION TESTS ===")
    print()
    
    passed = 0
    total = len(test_cases)
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"{i}. {test_case['name']}")
        print(f"   Code: {test_case['code']}")
        
        result = executor.execute_python_code(test_case['code'], '')
        
        # Check if test passed
        expected = test_case['expected']
        if isinstance(expected, list):
            success = all(exp in result['output'] for exp in expected) if result['output'] else False
        else:
            success = expected in result['output'] if result['output'] else False
        
        status = '✅' if success else '❌'
        print(f"   {status} Result: {success}")
        print(f"   Output: [{result['output'].strip()}]")
        
        if result['error']:
            print(f"   Error: {result['error']}")
        
        if success:
            passed += 1
        
        print()
    
    print("="*60)
    print(f"🎯 RESULTS: {passed}/{total} tests passed ({passed/total*100:.1f}%)")
    
    if passed == total:
        print("🎉 ALL PYTHON FUNCTION TESTS PASSED!")
        print("✅ Single-line function definitions work perfectly")
        print("✅ Function calls with parameters work correctly") 
        print("✅ Function return values are properly captured")
        print("✅ Print statements inside functions work as expected")
        print()
        print("🚀 Python function execution is fully operational!")
    else:
        print(f"⚠️  {total - passed} tests failed. Please review the issues above.")
    
    return passed == total

if __name__ == '__main__':
    test_all_python_functions()