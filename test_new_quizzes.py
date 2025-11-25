#!/usr/bin/env python3
"""
Test the new enhanced quizzes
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

from coding_quiz.models import CodingQuiz, CodingChallenge
from coding_quiz.utils import SafeCodeExecutor

def test_new_quizzes():
    print("🧪 Testing New Enhanced Quizzes\n")
    
    executor = SafeCodeExecutor()
    
    # Test each quiz
    quizzes = CodingQuiz.objects.all()
    print(f"Found {quizzes.count()} quizzes\n")
    
    for quiz in quizzes:
        print(f"📚 Testing Quiz: {quiz.title}")
        print(f"   Subject: {quiz.subject}, Difficulty: {quiz.difficulty}")
        print(f"   Challenges: {quiz.challenges.count()}")
        
        # Test first challenge of each quiz
        first_challenge = quiz.challenges.first()
        if first_challenge:
            print(f"   Testing Challenge: {first_challenge.title}")
            
            # Check test cases format
            if isinstance(first_challenge.test_cases, list) and len(first_challenge.test_cases) > 0:
                print(f"   ✅ Enhanced test cases: {len(first_challenge.test_cases)} cases")
                
                # Test the starter code
                test_case = first_challenge.test_cases[0]
                expected_output = test_case.get('expected_output', '')
                
                print(f"   Expected output: {repr(expected_output)}")
                
                # Execute the starter code
                try:
                    result = executor.execute_multiple_test_cases(
                        first_challenge.starter_code, 
                        first_challenge.test_cases, 
                        quiz.subject
                    )
                    
                    status = "✅ PASS" if result['success'] else "❌ FAIL"
                    print(f"   Execution result: {status}")
                    print(f"   Score: {result['total_score']}/{result['max_score']}")
                    
                    if not result['success'] and result['test_results']:
                        for i, test_result in enumerate(result['test_results']):
                            if not test_result['passed']:
                                print(f"     Test {i+1} failed:")
                                print(f"       Expected: {repr(test_result['expected_output'])}")
                                print(f"       Actual: {repr(test_result['actual_output'])}")
                                if test_result.get('error'):
                                    print(f"       Error: {test_result['error']}")
                    
                except Exception as e:
                    print(f"   ❌ Execution failed: {e}")
            else:
                print(f"   ❌ Invalid test cases format")
        
        print()  # Empty line between quizzes
    
    # Test specific cases
    print("🎯 Testing Specific Cases:\n")
    
    # Test Python Hello World
    python_quiz = CodingQuiz.objects.filter(subject='python').first()
    if python_quiz:
        hello_challenge = python_quiz.challenges.filter(title='Hello World').first()
        if hello_challenge:
            print("Testing Python Hello World:")
            result = executor.execute_multiple_test_cases(
                'print("Hello, World!")', 
                hello_challenge.test_cases, 
                'python'
            )
            print(f"  Result: {'✅ SUCCESS' if result['success'] else '❌ FAILED'}")
    
    # Test JavaScript console output
    js_quiz = CodingQuiz.objects.filter(subject='javascript').first()
    if js_quiz:
        console_challenge = js_quiz.challenges.filter(title='Console Output').first()
        if console_challenge:
            print("Testing JavaScript Console Output:")
            try:
                result = executor.execute_multiple_test_cases(
                    'console.log("Hello, JavaScript!");', 
                    console_challenge.test_cases, 
                    'javascript'
                )
                print(f"  Result: {'✅ SUCCESS' if result['success'] else '❌ FAILED'}")
            except Exception as e:
                print(f"  Result: ⚠️  JavaScript not available ({str(e)[:30]}...)")
    
    print("\n✅ Quiz testing complete!")

if __name__ == "__main__":
    test_new_quizzes()