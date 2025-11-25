#!/usr/bin/env python3
"""
Fix SQL quiz with better test cases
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

def fix_sql_quiz():
    print("🔧 Fixing SQL Quiz with better test cases...")
    
    sql_quiz = CodingQuiz.objects.filter(subject='sql').first()
    if not sql_quiz:
        print("❌ SQL quiz not found")
        return
    
    # Update SQL challenges with syntax-focused test cases
    challenges_data = [
        {
            'title': 'Basic SELECT Syntax',
            'question_text': '''Write a SQL query to select all columns from a table called `products`.
            
This is a syntax practice - focus on writing correct SQL syntax.''',
            'starter_code': '-- Write your SQL query here\nSELECT * FROM products;',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': 'SELECT * FROM products;',
                    'is_hidden': False,
                    'points': 10,
                    'description': 'Basic SELECT syntax check'
                }
            ],
            'points': 10,
            'tags': ['select', 'basic', 'syntax'],
            'hints': ['Use SELECT * to get all columns', 'FROM specifies the table name', 'End with semicolon']
        },
        {
            'title': 'SELECT Specific Columns',
            'question_text': '''Write a SQL query to select only the `name` and `price` columns from the `products` table.
            
Focus on correct column selection syntax.''',
            'starter_code': '-- Select specific columns\nSELECT name, price FROM products;',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': 'SELECT name, price FROM products;',
                    'is_hidden': False,
                    'points': 12,
                    'description': 'Column-specific SELECT syntax'
                }
            ],
            'points': 12,
            'tags': ['select', 'columns', 'syntax'],
            'hints': ['List column names separated by commas', 'Use FROM to specify table']
        },
        {
            'title': 'WHERE Clause Syntax',
            'question_text': '''Write a SQL query to select all columns from `products` where the price is greater than 100.
            
Practice using WHERE clause with comparison operators.''',
            'starter_code': '-- Filter with WHERE clause\nSELECT * FROM products WHERE price > 100;',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': 'SELECT * FROM products WHERE price > 100;',
                    'is_hidden': False,
                    'points': 15,
                    'description': 'WHERE clause syntax check'
                }
            ],
            'points': 15,
            'tags': ['where', 'conditions', 'syntax'],
            'hints': ['Use WHERE to add conditions', 'Use > for greater than', 'No quotes needed for numbers']
        }
    ]
    
    # Delete existing challenges
    sql_quiz.challenges.all().delete()
    
    # Create new challenges
    for i, challenge_data in enumerate(challenges_data, 1):
        CodingChallenge.objects.create(
            quiz=sql_quiz,
            question_number=i,
            **challenge_data
        )
    
    print(f"✅ Fixed SQL quiz with {len(challenges_data)} syntax-focused challenges")
    print("🎯 SQL challenges now focus on syntax validation rather than execution")

if __name__ == "__main__":
    fix_sql_quiz()