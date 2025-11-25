#!/usr/bin/env python3
"""
Create enhanced coding quizzes with proper test cases format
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

from coding_quiz.models import CodingQuiz, CodingChallenge, CodingSubmission, CodingQuizAttempt
from accounts.models import User

def clear_old_data():
    """Remove all existing coding quiz data"""
    print("🗑️  Clearing old quiz data...")
    
    # Clear submissions and attempts first (due to foreign keys)
    deleted_submissions = CodingSubmission.objects.all().delete()[0]
    deleted_attempts = CodingQuizAttempt.objects.all().delete()[0]
    
    # Clear challenges and quizzes
    deleted_challenges = CodingChallenge.objects.all().delete()[0]
    deleted_quizzes = CodingQuiz.objects.all().delete()[0]
    
    print(f"   Deleted {deleted_submissions} submissions")
    print(f"   Deleted {deleted_attempts} attempts")
    print(f"   Deleted {deleted_challenges} challenges")
    print(f"   Deleted {deleted_quizzes} quizzes")

def create_python_basics_quiz(user):
    """Create Python Basics Quiz with enhanced test cases"""
    print("🐍 Creating Python Basics Quiz...")
    
    quiz = CodingQuiz.objects.create(
        title="Python Programming Fundamentals",
        slug="python-fundamentals",
        description="Master the fundamentals of Python programming with hands-on coding challenges",
        subject="python",
        difficulty="easy",
        time_limit=45,
        created_by=user,
        is_active=True
    )
    
    challenges = [
        {
            'title': 'Hello World',
            'question_text': '''Write a Python program that prints "Hello, World!" to the console.
            
This is the classic first program that every programmer writes!''',
            'starter_code': '# Write your code here\nprint("Hello, World!")',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': 'Hello, World!\n',
                    'is_hidden': False,
                    'points': 10,
                    'description': 'Basic hello world output'
                }
            ],
            'points': 10,
            'tags': ['basics', 'print', 'strings'],
            'hints': ['Use the print() function', 'Make sure to match the exact capitalization and punctuation']
        },
        {
            'title': 'Simple Math',
            'question_text': '''Create a program that calculates and prints the sum of two numbers: 15 and 27.
            
Print only the result (the sum).''',
            'starter_code': '# Calculate the sum of 15 and 27\nresult = 15 + 27\nprint(result)',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': '42\n',
                    'is_hidden': False,
                    'points': 10,
                    'description': 'Sum of 15 and 27'
                }
            ],
            'points': 10,
            'tags': ['arithmetic', 'variables'],
            'hints': ['Use the + operator for addition', 'Store the result in a variable']
        },
        {
            'title': 'Variable Assignment',
            'question_text': '''Create three variables:
- name = "Alice"
- age = 25
- city = "New York"

Then print them in this exact format: "Alice is 25 years old and lives in New York"''',
            'starter_code': '# Create the variables\nname = "Alice"\nage = 25\ncity = "New York"\n\n# Print the formatted message\nprint(f"{name} is {age} years old and lives in {city}")',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': 'Alice is 25 years old and lives in New York\n',
                    'is_hidden': False,
                    'points': 15,
                    'description': 'Formatted string output'
                }
            ],
            'points': 15,
            'tags': ['variables', 'strings', 'formatting'],
            'hints': ['Use f-string formatting with {}', 'Make sure the message matches exactly']
        },
        {
            'title': 'List Operations',
            'question_text': '''Create a list with the numbers [1, 2, 3, 4, 5].
Add the number 6 to the end of the list.
Print the length of the list.''',
            'starter_code': '# Create the list\nnumbers = [1, 2, 3, 4, 5]\n\n# Add 6 to the end\nnumbers.append(6)\n\n# Print the length\nprint(len(numbers))',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': '6\n',
                    'is_hidden': False,
                    'points': 15,
                    'description': 'Length after appending'
                }
            ],
            'points': 15,
            'tags': ['lists', 'append', 'len'],
            'hints': ['Use append() to add to the end', 'Use len() to get the length']
        },
        {
            'title': 'Simple Function',
            'question_text': '''Write a function called `greet` that takes a name as parameter and returns "Hello, [name]!".
Then call the function with "Python" and print the result.''',
            'starter_code': '# Define the function\ndef greet(name):\n    return f"Hello, {name}!"\n\n# Call the function and print result\nresult = greet("Python")\nprint(result)',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': 'Hello, Python!\n',
                    'is_hidden': False,
                    'points': 20,
                    'description': 'Function with parameter'
                }
            ],
            'points': 20,
            'tags': ['functions', 'parameters', 'return'],
            'hints': ['Use def to define a function', 'Use return to send back a value', 'Use f-strings for formatting']
        }
    ]
    
    for i, challenge_data in enumerate(challenges, 1):
        CodingChallenge.objects.create(
            quiz=quiz,
            question_number=i,
            **challenge_data
        )
    
    print(f"   ✅ Created {len(challenges)} Python challenges")
    return quiz

def create_javascript_basics_quiz(user):
    """Create JavaScript Basics Quiz"""
    print("🟨 Creating JavaScript Basics Quiz...")
    
    quiz = CodingQuiz.objects.create(
        title="JavaScript Programming Basics",
        slug="javascript-basics",
        description="Learn JavaScript fundamentals with interactive coding exercises",
        subject="javascript",
        difficulty="easy",
        time_limit=40,
        created_by=user,
        is_active=True
    )
    
    challenges = [
        {
            'title': 'Console Output',
            'question_text': '''Write JavaScript code that prints "Hello, JavaScript!" to the console.
            
Use console.log() to output the message.''',
            'starter_code': '// Write your code here\nconsole.log("Hello, JavaScript!");',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': 'Hello, JavaScript!\n',
                    'is_hidden': False,
                    'points': 10,
                    'description': 'Basic console output'
                }
            ],
            'points': 10,
            'tags': ['basics', 'console', 'strings'],
            'hints': ['Use console.log()', 'Put the string in quotes']
        },
        {
            'title': 'Variable Declaration',
            'question_text': '''Create a variable called `message` with the value "Learning JavaScript".
Then log this variable to the console.''',
            'starter_code': '// Create the variable\nlet message = "Learning JavaScript";\n\n// Log it to console\nconsole.log(message);',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': 'Learning JavaScript\n',
                    'is_hidden': False,
                    'points': 12,
                    'description': 'Variable declaration and output'
                }
            ],
            'points': 12,
            'tags': ['variables', 'let', 'console'],
            'hints': ['Use let to declare a variable', 'Log the variable name, not the string']
        },
        {
            'title': 'Simple Function',
            'question_text': '''Write a function called `add` that takes two parameters and returns their sum.
Then call the function with arguments 5 and 3, and log the result.''',
            'starter_code': '// Define the function\nfunction add(a, b) {\n    return a + b;\n}\n\n// Call and log the result\nconsole.log(add(5, 3));',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': '8\n',
                    'is_hidden': False,
                    'points': 18,
                    'description': 'Function definition and call'
                }
            ],
            'points': 18,
            'tags': ['functions', 'parameters', 'return'],
            'hints': ['Use function keyword', 'Return the sum of parameters', 'Call with add(5, 3)']
        },
        {
            'title': 'Array Operations',
            'question_text': '''Create an array with numbers [10, 20, 30].
Add the number 40 to the end of the array.
Log the length of the array.''',
            'starter_code': '// Create the array\nlet numbers = [10, 20, 30];\n\n// Add 40 to the end\nnumbers.push(40);\n\n// Log the length\nconsole.log(numbers.length);',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': '4\n',
                    'is_hidden': False,
                    'points': 20,
                    'description': 'Array manipulation and length'
                }
            ],
            'points': 20,
            'tags': ['arrays', 'push', 'length'],
            'hints': ['Use push() to add to end', 'Use .length property for size']
        }
    ]
    
    for i, challenge_data in enumerate(challenges, 1):
        CodingChallenge.objects.create(
            quiz=quiz,
            question_number=i,
            **challenge_data
        )
    
    print(f"   ✅ Created {len(challenges)} JavaScript challenges")
    return quiz

def create_sql_basics_quiz(user):
    """Create SQL Basics Quiz"""
    print("🗃️  Creating SQL Basics Quiz...")
    
    quiz = CodingQuiz.objects.create(
        title="SQL Query Fundamentals",
        slug="sql-fundamentals",
        description="Master SQL basics with hands-on database queries",
        subject="sql",
        difficulty="easy",
        time_limit=35,
        created_by=user,
        is_active=True
    )
    
    challenges = [
        {
            'title': 'Select All Records',
            'question_text': '''Write a SQL query to select all columns from a table called `users`.
            
The table has columns: id, name, email, age''',
            'starter_code': '-- Write your SQL query here\nSELECT * FROM users;',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': 'Query executed successfully',
                    'is_hidden': False,
                    'points': 10,
                    'description': 'Basic SELECT query'
                }
            ],
            'points': 10,
            'tags': ['select', 'basic', 'tables'],
            'hints': ['Use SELECT * to get all columns', 'FROM specifies the table', 'End with semicolon']
        },
        {
            'title': 'Select Specific Columns',
            'question_text': '''Write a SQL query to select only the `name` and `email` columns from the `users` table.''',
            'starter_code': '-- Select specific columns\nSELECT name, email FROM users;',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': 'Query executed successfully',
                    'is_hidden': False,
                    'points': 12,
                    'description': 'Column-specific SELECT'
                }
            ],
            'points': 12,
            'tags': ['select', 'columns'],
            'hints': ['List column names separated by commas', 'Use FROM to specify table']
        },
        {
            'title': 'WHERE Condition',
            'question_text': '''Write a SQL query to select all columns from `users` where the age is greater than 25.''',
            'starter_code': '-- Filter with WHERE clause\nSELECT * FROM users WHERE age > 25;',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': 'Query executed successfully',
                    'is_hidden': False,
                    'points': 15,
                    'description': 'WHERE clause with condition'
                }
            ],
            'points': 15,
            'tags': ['where', 'conditions', 'filtering'],
            'hints': ['Use WHERE to add conditions', 'Use > for greater than', 'No quotes needed for numbers']
        }
    ]
    
    for i, challenge_data in enumerate(challenges, 1):
        CodingChallenge.objects.create(
            quiz=quiz,
            question_number=i,
            **challenge_data
        )
    
    print(f"   ✅ Created {len(challenges)} SQL challenges")
    return quiz

def create_advanced_python_quiz(user):
    """Create Advanced Python Quiz"""
    print("🐍+ Creating Advanced Python Quiz...")
    
    quiz = CodingQuiz.objects.create(
        title="Advanced Python Programming",
        slug="python-advanced",
        description="Challenge yourself with advanced Python concepts and algorithms",
        subject="python",
        difficulty="medium",
        time_limit=60,
        created_by=user,
        is_active=True
    )
    
    challenges = [
        {
            'title': 'List Comprehension',
            'question_text': '''Create a list comprehension that generates squares of even numbers from 1 to 10.
Print the resulting list.

Expected output: [4, 16, 36, 64, 100]''',
            'starter_code': '# Create list comprehension for squares of even numbers\nsquares = [x**2 for x in range(1, 11) if x % 2 == 0]\nprint(squares)',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': '[4, 16, 36, 64, 100]\n',
                    'is_hidden': False,
                    'points': 25,
                    'description': 'List comprehension with condition'
                }
            ],
            'points': 25,
            'tags': ['list-comprehension', 'loops', 'conditions'],
            'hints': ['Use [expression for item in iterable if condition]', 'Check if x % 2 == 0 for even numbers', 'Use x**2 for squares']
        },
        {
            'title': 'Dictionary Operations',
            'question_text': '''Given a list of words, create a dictionary where keys are words and values are their lengths.
Words: ["python", "javascript", "sql", "html", "css"]

Print the dictionary.''',
            'starter_code': '# Create dictionary with word lengths\nwords = ["python", "javascript", "sql", "html", "css"]\nword_lengths = {word: len(word) for word in words}\nprint(word_lengths)',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': "{'python': 6, 'javascript': 10, 'sql': 3, 'html': 4, 'css': 3}\n",
                    'is_hidden': False,
                    'points': 20,
                    'description': 'Dictionary comprehension'
                }
            ],
            'points': 20,
            'tags': ['dictionaries', 'comprehension', 'len'],
            'hints': ['Use dictionary comprehension {key: value for item in iterable}', 'Use len() to get word length']
        },
        {
            'title': 'Function with Default Parameters',
            'question_text': '''Write a function called `calculate_area` that calculates the area of a rectangle.
- Parameters: length, width (default value 1)
- Return the area (length * width)

Call the function with:
1. calculate_area(5, 3) and print the result
2. calculate_area(7) and print the result''',
            'starter_code': '# Function with default parameter\ndef calculate_area(length, width=1):\n    return length * width\n\n# Test calls\nprint(calculate_area(5, 3))\nprint(calculate_area(7))',
            'test_cases': [
                {
                    'input': '',
                    'expected_output': '15\n7\n',
                    'is_hidden': False,
                    'points': 20,
                    'description': 'Function with default parameters'
                }
            ],
            'points': 20,
            'tags': ['functions', 'default-parameters', 'multiplication'],
            'hints': ['Set default value with parameter=value', 'Return length * width', 'Call function twice as shown']
        }
    ]
    
    for i, challenge_data in enumerate(challenges, 1):
        CodingChallenge.objects.create(
            quiz=quiz,
            question_number=i,
            **challenge_data
        )
    
    print(f"   ✅ Created {len(challenges)} Advanced Python challenges")
    return quiz

def main():
    """Main function to recreate all quizzes"""
    print("🚀 Creating Enhanced Coding Quizzes\n")
    
    # Get or create a superuser
    user = User.objects.filter(is_superuser=True).first()
    if not user:
        print("❌ No superuser found. Please create a superuser first.")
        return
    
    print(f"Using user: {user.username}\n")
    
    # Clear old data
    clear_old_data()
    print()
    
    # Create new enhanced quizzes
    quizzes = []
    quizzes.append(create_python_basics_quiz(user))
    quizzes.append(create_javascript_basics_quiz(user))
    quizzes.append(create_sql_basics_quiz(user))
    quizzes.append(create_advanced_python_quiz(user))
    
    print(f"\n🎉 Successfully created {len(quizzes)} enhanced quizzes!")
    
    # Summary
    total_challenges = sum(quiz.challenges.count() for quiz in quizzes)
    print(f"📊 Total challenges created: {total_challenges}")
    
    print("\n📚 Quiz Summary:")
    for quiz in quizzes:
        print(f"   • {quiz.title} ({quiz.challenges.count()} challenges, {quiz.difficulty} difficulty)")
    
    print("\n✅ All quizzes are ready with enhanced test cases format!")
    print("🌐 You can now test them in the web interface at: http://127.0.0.1:8000/en/coding-quiz/")

if __name__ == "__main__":
    main()