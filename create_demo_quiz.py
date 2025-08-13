#!/usr/bin/env python
"""
Complete end-to-end test of the SQL quiz database setup system
This creates a full quiz with challenges and tests the entire workflow
"""
import os
import sys
import django

# Configure Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model
from coding_quiz.models import CodingQuiz, CodingChallenge
from coding_quiz.utils import SafeCodeExecutor

User = get_user_model()

def create_complete_sql_quiz():
    """Create a complete SQL quiz with database setup and multiple challenges"""
    
    # Get or create admin user
    user, created = User.objects.get_or_create(
        username='admin',
        defaults={
            'email': 'admin@example.com',
            'is_staff': True,
            'is_superuser': True
        }
    )
    if created:
        user.set_password('admin123')
        user.save()
    
    # Create comprehensive SQL quiz
    quiz = CodingQuiz.objects.create(
        title='Employee Database Management',
        slug='employee-database-quiz',
        description='Learn SQL by working with an employee database system',
        subject='sql',
        difficulty='medium',
        time_limit=45,
        database_setup_method='schema_text',
        database_schema="""
        -- Employee Database Schema
        CREATE TABLE departments (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            budget DECIMAL(12,2)
        );

        INSERT INTO departments (name, budget) VALUES 
        ('Engineering', 500000.00),
        ('Marketing', 200000.00),
        ('Sales', 300000.00),
        ('HR', 150000.00);

        CREATE TABLE employees (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department_id INTEGER,
            salary DECIMAL(10,2),
            hire_date DATE,
            position TEXT,
            FOREIGN KEY (department_id) REFERENCES departments(id)
        );

        INSERT INTO employees (name, department_id, salary, hire_date, position) VALUES 
        ('Alice Johnson', 1, 75000.00, '2022-01-15', 'Software Engineer'),
        ('Bob Smith', 1, 85000.00, '2021-03-20', 'Senior Developer'),
        ('Charlie Brown', 2, 55000.00, '2023-02-10', 'Marketing Specialist'),
        ('Diana Prince', 3, 60000.00, '2022-05-30', 'Sales Representative'),
        ('Eve Adams', 4, 65000.00, '2021-08-15', 'HR Manager'),
        ('Frank Wilson', 1, 95000.00, '2020-01-10', 'Lead Engineer'),
        ('Grace Lee', 2, 70000.00, '2021-11-05', 'Marketing Manager'),
        ('Henry Davis', 3, 80000.00, '2020-09-12', 'Sales Manager');

        CREATE TABLE projects (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            department_id INTEGER,
            budget DECIMAL(10,2),
            start_date DATE,
            end_date DATE,
            status TEXT DEFAULT 'active',
            FOREIGN KEY (department_id) REFERENCES departments(id)
        );

        INSERT INTO projects (name, department_id, budget, start_date, end_date, status) VALUES 
        ('Website Redesign', 1, 50000.00, '2024-01-01', '2024-06-30', 'active'),
        ('Marketing Campaign Q1', 2, 25000.00, '2024-01-15', '2024-03-31', 'completed'),
        ('Sales Training Program', 3, 15000.00, '2024-02-01', '2024-04-30', 'active'),
        ('Employee Wellness Initiative', 4, 10000.00, '2024-01-01', '2024-12-31', 'active');
        """,
        created_by=user
    )
    
    # Challenge 1: Basic SELECT
    challenge1 = CodingChallenge.objects.create(
        quiz=quiz,
        question_number=1,
        title='List All Employees',
        question_text="""
        Write a SQL query to select all employee names and their positions.
        Order the results by name alphabetically.
        """,
        expected_output="""name | position
Alice Johnson | Software Engineer
Bob Smith | Senior Developer
Charlie Brown | Marketing Specialist
Diana Prince | Sales Representative
Eve Adams | HR Manager
Frank Wilson | Lead Engineer
Grace Lee | Marketing Manager
Henry Davis | Sales Manager""",
        points=5
    )
    
    # Challenge 2: JOIN query
    challenge2 = CodingChallenge.objects.create(
        quiz=quiz,
        question_number=2,
        title='Employees by Department',
        question_text="""
        Write a SQL query to show employee names along with their department names.
        Only include employees from the Engineering department.
        Order by employee name.
        """,
        expected_output="""name | name
Alice Johnson | Engineering
Bob Smith | Engineering
Frank Wilson | Engineering""",
        points=10
    )
    
    # Challenge 3: Aggregation
    challenge3 = CodingChallenge.objects.create(
        quiz=quiz,
        question_number=3,
        title='Department Salary Summary',
        question_text="""
        Write a SQL query to calculate the average salary for each department.
        Show department name and average salary (rounded to 2 decimal places).
        Order by average salary descending.
        """,
        expected_output="""name | avg_salary
Engineering | 85000.0
Sales | 70000.0
Marketing | 62500.0
HR | 65000.0""",
        points=15
    )
    
    # Challenge 4: Complex query
    challenge4 = CodingChallenge.objects.create(
        quiz=quiz,
        question_number=4,
        title='High-Budget Projects',
        question_text="""
        Write a SQL query to find all active projects with budget > 20000.
        Show project name, department name, and budget.
        Order by budget descending.
        """,
        expected_output="""name | name | budget
Website Redesign | Engineering | 50000.0""",
        points=20
    )
    
    print(f"✅ Created quiz: {quiz.title}")
    print(f"✅ Created {quiz.challenges.count()} challenges")
    
    return quiz

def test_all_challenges(quiz):
    """Test all challenges in the quiz"""
    executor = SafeCodeExecutor(timeout=10)
    
    # Test solutions for each challenge
    test_solutions = [
        "SELECT name, position FROM employees ORDER BY name;",
        """SELECT e.name, d.name 
           FROM employees e 
           JOIN departments d ON e.department_id = d.id 
           WHERE d.name = 'Engineering' 
           ORDER BY e.name;""",
        """SELECT d.name, AVG(e.salary) as avg_salary
           FROM departments d 
           JOIN employees e ON d.id = e.department_id 
           GROUP BY d.name 
           ORDER BY avg_salary DESC;""",
        """SELECT p.name, d.name, p.budget
           FROM projects p 
           JOIN departments d ON p.department_id = d.id 
           WHERE p.status = 'active' AND p.budget > 20000 
           ORDER BY p.budget DESC;"""
    ]
    
    challenges = quiz.challenges.all().order_by('question_number')
    
    print(f"\n=== Testing {len(challenges)} Challenges ===")
    
    all_passed = True
    for i, (challenge, solution) in enumerate(zip(challenges, test_solutions), 1):
        print(f"\n--- Challenge {i}: {challenge.title} ---")
        print(f"SQL: {solution}")
        
        result = executor.execute_sql_code(solution, quiz)
        
        if result['success']:
            print(f"✅ Executed successfully")
            print(f"Output:\n{result['output']}")
            print(f"Execution time: {result['execution_time']:.3f}s")
        else:
            print(f"❌ Execution failed: {result['error']}")
            all_passed = False
    
    return all_passed

def main():
    """Main test function"""
    print("🚀 Creating Complete SQL Quiz with Database Setup\n")
    
    try:
        # Create the quiz
        quiz = create_complete_sql_quiz()
        
        # Test all challenges
        success = test_all_challenges(quiz)
        
        if success:
            print(f"\n🎉 All tests passed! Quiz '{quiz.title}' is ready for students.")
            print(f"🔗 Admin URL: http://127.0.0.1:8000/admin/coding_quiz/codingquiz/{quiz.id}/change/")
            print(f"🎯 Quiz URL: http://127.0.0.1:8000/coding-quiz/quiz/{quiz.slug}/")
        else:
            print("\n❌ Some tests failed. Check the output above.")
        
        # Keep the quiz for manual testing
        print(f"\n📚 Quiz kept in database for manual testing. Delete when done:")
        print(f"   Quiz ID: {quiz.id}")
        print(f"   Slug: {quiz.slug}")
        
    except Exception as e:
        print(f"\n💥 Error: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
