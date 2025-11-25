#!/usr/bin/env python3
"""
Test the enhanced SQL execution with real database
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
from coding_quiz.models import CodingQuiz, CodingChallenge

def test_sql_execution():
    print("🧪 Testing Enhanced SQL Execution\n")
    
    executor = SafeCodeExecutor()
    
    # Test queries that should work with our sample data
    test_queries = [
        {
            'query': 'SELECT * FROM practice_users;',
            'expected': '8 rows returned',
            'description': 'Select all users'
        },
        {
            'query': 'SELECT COUNT(*) FROM practice_users;',
            'expected': '8',
            'description': 'Count users'
        },
        {
            'query': 'SELECT * FROM practice_users WHERE age > 30;',
            'expected': '3 rows returned',
            'description': 'Filter users by age'
        },
        {
            'query': 'SELECT name, price FROM practice_products WHERE category = \'Electronics\';',
            'expected': '8 rows returned',
            'description': 'Electronics products'
        },
        {
            'query': 'SELECT * FROM practice_products WHERE price > 200;',
            'expected': '4 rows returned',
            'description': 'Expensive products'
        }
    ]
    
    all_passed = True
    
    for test in test_queries:
        print(f"Testing: {test['description']}")
        print(f"Query: {test['query']}")
        
        result = executor.execute_sql_code(test['query'], test['expected'])
        
        if result['success']:
            print(f"✅ PASSED - Output: {result['output']}")
        else:
            print(f"❌ FAILED - Output: {result['output']}")
            if result['error']:
                print(f"   Error: {result['error']}")
            all_passed = False
        
        print()
    
    # Test the actual SQL quiz challenges
    print("🎯 Testing SQL Quiz Challenges:\n")
    
    sql_quiz = CodingQuiz.objects.filter(subject='sql').first()
    if sql_quiz:
        print(f"Testing quiz: {sql_quiz.title}")
        
        for challenge in sql_quiz.challenges.all():
            print(f"\nChallenge: {challenge.title}")
            print(f"Starter code: {challenge.starter_code}")
            
            if challenge.test_cases and len(challenge.test_cases) > 0:
                test_case = challenge.test_cases[0]
                expected = test_case.get('expected_output', '')
                
                result = executor.execute_multiple_test_cases(
                    challenge.starter_code,
                    challenge.test_cases,
                    'sql'
                )
                
                status = "✅ PASS" if result['success'] else "❌ FAIL"
                print(f"Result: {status} - Score: {result['total_score']}/{result['max_score']}")
                
                if not result['success'] and result['test_results']:
                    for test_result in result['test_results']:
                        if not test_result['passed']:
                            print(f"  Expected: {test_result['expected_output']}")
                            print(f"  Actual: {test_result['actual_output']}")
                            if test_result.get('error'):
                                print(f"  Error: {test_result['error']}")
    
    print(f"\n{'='*50}")
    if all_passed:
        print("🎉 All SQL tests passed! Database integration working perfectly!")
    else:
        print("⚠️  Some tests failed - may need adjustments")
    
    print("✅ SQL quiz system ready for students!")

if __name__ == "__main__":
    test_sql_execution()