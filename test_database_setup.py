#!/usr/bin/env python
"""
Test script for database setup functionality in SQL quizzes
"""
import os
import sys
import django

# Add the project directory to the path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Configure Django settings
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model
from coding_quiz.models import CodingQuiz, CodingChallenge
from coding_quiz.utils import SafeCodeExecutor

User = get_user_model()

def test_database_setup():
    """Test the database setup functionality"""
    
    # Create a test user if it doesn't exist
    user, created = User.objects.get_or_create(
        username='testuser',
        defaults={'email': 'test@example.com'}
    )
    if created:
        user.set_password('testpass123')
        user.save()
        print("✓ Created test user")
    
    # Create a SQL quiz with database setup
    quiz = CodingQuiz.objects.create(
        title='Test SQL Quiz with Database Setup',
        slug='test-sql-quiz-db-setup',
        description='Testing database initialization',
        subject='sql',
        difficulty='easy',
        database_setup_method='schema_text',
        database_schema="""
        CREATE TABLE students (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER,
            grade TEXT
        );
        
        INSERT INTO students (name, age, grade) VALUES 
        ('Alice', 20, 'A'),
        ('Bob', 19, 'B'),
        ('Charlie', 21, 'A'),
        ('Diana', 18, 'C');
        
        CREATE TABLE courses (
            id INTEGER PRIMARY KEY,
            course_name TEXT NOT NULL,
            credits INTEGER
        );
        
        INSERT INTO courses (course_name, credits) VALUES 
        ('Mathematics', 3),
        ('Physics', 4),
        ('Chemistry', 3);
        """,
        created_by=user
    )
    print(f"✓ Created SQL quiz: {quiz.title}")
    
    # Create a challenge
    challenge = CodingChallenge.objects.create(
        quiz=quiz,
        question_number=1,
        title='Select All Students',
        question_text='Write a SQL query to select all students from the students table.',
        expected_output='Alice\nBob\nCharlie\nDiana',
        points=10
    )
    print(f"✓ Created challenge: {challenge.title}")
    
    # Test the SafeCodeExecutor with database setup
    executor = SafeCodeExecutor(timeout=5)
    
    # Test SQL code that should work with the initialized database
    test_sql = "SELECT name FROM students ORDER BY name;"
    
    print("\n--- Testing SQL Execution with Database Setup ---")
    result = executor.execute_sql_code(test_sql, quiz)
    
    print(f"Success: {result['success']}")
    print(f"Output: {result['output']}")
    print(f"Error: {result['error']}")
    print(f"Execution time: {result['execution_time']:.3f}s")
    
    # Test another query
    test_sql2 = "SELECT COUNT(*) as student_count FROM students;"
    print("\n--- Testing Count Query ---")
    result2 = executor.execute_sql_code(test_sql2, quiz)
    
    print(f"Success: {result2['success']}")
    print(f"Output: {result2['output']}")
    print(f"Error: {result2['error']}")
    
    # Test a join query
    test_sql3 = """
    SELECT s.name, s.grade 
    FROM students s 
    WHERE s.age >= 20 
    ORDER BY s.name;
    """
    print("\n--- Testing Filter Query ---")
    result3 = executor.execute_sql_code(test_sql3, quiz)
    
    print(f"Success: {result3['success']}")
    print(f"Output: {result3['output']}")
    print(f"Error: {result3['error']}")
    
    # Clean up
    print("\n--- Cleanup ---")
    quiz.delete()
    print("✓ Test quiz deleted")
    
    return result['success'] and result2['success'] and result3['success']

if __name__ == "__main__":
    print("=== Testing Database Setup Functionality ===\n")
    
    try:
        success = test_database_setup()
        
        if success:
            print("\n🎉 All tests passed! Database setup is working correctly.")
        else:
            print("\n❌ Some tests failed. Check the output above.")
            
    except Exception as e:
        print(f"\n💥 Test failed with exception: {str(e)}")
        import traceback
        traceback.print_exc()
