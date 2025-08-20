from django.contrib.auth import get_user_model
from coding_quiz.models import CodingQuiz, CodingChallenge

User = get_user_model()
admin_user = User.objects.filter(is_superuser=True).first()

# Python Quiz
python_quiz = CodingQuiz.objects.create(
    title="Python Basics Quiz",
    description="Test your basic Python skills with 5 easy challenges.",
    subject="python",
    difficulty="easy",
    time_limit=30,
    is_active=True,
    created_by=admin_user,
)

python_challenges = [
    {
        "title": "Print Hello World",
        "question_text": "Write a Python program to print 'Hello World'",
        "starter_code": "# Write your code here\n",
        "expected_output": "Hello World",
        "points": 10,
    },
    {
        "title": "Sum of Two Numbers",
        "question_text": "Write a function that returns the sum of two numbers.",
        "starter_code": "def add(a, b):\n    # Write your code here\n",
        "expected_output": "7",  # Example: add(3, 4)
        "test_input": "3,4",
        "points": 10,
    },
    {
        "title": "List Length",
        "question_text": "Return the length of a given list.",
        "starter_code": "def list_length(lst):\n    # Write your code here\n",
        "expected_output": "3",  # Example: list_length([1,2,3])
        "test_input": "[1,2,3]",
        "points": 10,
    },
    {
        "title": "Reverse String",
        "question_text": "Write a function to reverse a string.",
        "starter_code": "def reverse_string(s):\n    # Write your code here\n",
        "expected_output": "cba",  # Example: reverse_string('abc')
        "test_input": "abc",
        "points": 10,
    },
    {
        "title": "Find Maximum",
        "question_text": "Return the maximum number in a list.",
        "starter_code": "def find_max(lst):\n    # Write your code here\n",
        "expected_output": "9",  # Example: find_max([2,9,5])
        "test_input": "[2,9,5]",
        "points": 10,
    },
]

for i, ch in enumerate(python_challenges, start=1):
    CodingChallenge.objects.create(
        quiz=python_quiz,
        question_number=i,
        title=ch["title"],
        question_text=ch["question_text"],
        starter_code=ch.get("starter_code", ""),
        expected_output=ch["expected_output"],
        test_input=ch.get("test_input", ""),
        points=ch["points"],
    )

# SQL Quiz
sql_schema = """
CREATE TABLE employees (
    id INTEGER PRIMARY KEY,
    name TEXT,
    department TEXT,
    salary INTEGER
);
INSERT INTO employees (name, department, salary) VALUES
    ('Alice', 'HR', 50000),
    ('Bob', 'Engineering', 70000),
    ('Charlie', 'Sales', 45000);
"""

sql_quiz = CodingQuiz.objects.create(
    title="SQL Basics Quiz",
    description="Test your basic SQL skills with 5 easy challenges.",
    subject="sql",
    difficulty="easy",
    time_limit=30,
    is_active=True,
    created_by=admin_user,
    database_setup_method="schema_text",
    database_schema=sql_schema,
)

sql_challenges = [
    {
        "title": "Select All Employees",
        "question_text": "Write an SQL query to select all employees.",
        "starter_code": "SELECT * FROM employees;",
        "expected_output": "Alice,HR,50000\nBob,Engineering,70000\nCharlie,Sales,45000",
        "points": 10,
    },
    {
        "title": "Count Employees",
        "question_text": "Write an SQL query to count the number of employees.",
        "starter_code": "SELECT COUNT(*) FROM employees;",
        "expected_output": "3",
        "points": 10,
    },
    {
        "title": "Highest Salary",
        "question_text": "Write an SQL query to find the employee with the highest salary.",
        "starter_code": "SELECT name FROM employees ORDER BY salary DESC LIMIT 1;",
        "expected_output": "Bob",
        "points": 10,
    },
    {
        "title": "HR Employees",
        "question_text": "Write an SQL query to select all employees in the HR department.",
        "starter_code": "SELECT name FROM employees WHERE department = 'HR';",
        "expected_output": "Alice",
        "points": 10,
    },
    {
        "title": "Total Salary",
        "question_text": "Write an SQL query to calculate the total salary of all employees.",
        "starter_code": "SELECT SUM(salary) FROM employees;",
        "expected_output": "165000",
        "points": 10,
    },
]

for i, ch in enumerate(sql_challenges, start=1):
    CodingChallenge.objects.create(
        quiz=sql_quiz,
        question_number=i,
        title=ch["title"],
        question_text=ch["question_text"],
        starter_code=ch.get("starter_code", ""),
        expected_output=ch["expected_output"],
        points=ch["points"],
    )

print("Sample quizzes created successfully.")
