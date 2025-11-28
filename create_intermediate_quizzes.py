#!/usr/bin/env python3
"""
Create Additional Intermediate Quizzes
"""

import os
import sys
import django

sys.path.append(os.path.dirname(__file__))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth import get_user_model
from coding_quiz.models import CodingQuiz, CodingChallenge

User = get_user_model()

def create_intermediate_python_quiz():
    """Create an intermediate Python quiz focused on practical programming"""
    print("Creating Intermediate Python Programming Quiz...")
    
    admin_user = User.objects.filter(is_superuser=True).first()
    
    quiz = CodingQuiz.objects.create(
        title="Practical Python Programming",
        description="Intermediate Python programming challenges covering file handling, error management, regular expressions, and practical problem-solving.",
        subject="python",
        difficulty="medium",
        time_limit=45,
        is_active=True,
        created_by=admin_user,
    )
    
    challenges = [
        {
            "question_number": 1,
            "title": "File Word Counter",
            "question_text": """Create a function that counts word frequencies in a text string.

Requirements:
- Function name: count_words
- Parameter: text (string)
- Return: dictionary with word counts (case-insensitive)
- Ignore punctuation and extra spaces
- Words should be lowercase in the result""",
            "starter_code": """import re

def count_words(text):
    # Your implementation here
    pass

# Test your function
text = "Hello world! Hello Python. Python is great."
result = count_words(text)
print(sorted(result.items()))""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "[('great', 1), ('hello', 2), ('is', 1), ('python', 2), ('world', 1)]",
                    "is_hidden": False,
                    "points": 10,
                    "description": "Count word frequencies in text"
                }
            ],
            "points": 20
        },
        {
            "question_number": 2,
            "title": "Exception Handling",
            "question_text": """Create a robust division function with proper error handling.

Requirements:
- Function name: safe_divide
- Parameters: a, b (numbers)
- Handle division by zero: return "Error: Division by zero"
- Handle invalid types: return "Error: Invalid input types"
- Return the result as float for valid operations""",
            "starter_code": """def safe_divide(a, b):
    # Your implementation here
    pass

# Test cases
print(safe_divide(10, 2))      # Should return 5.0
print(safe_divide(10, 0))      # Should return error message
print(safe_divide("10", 2))    # Should return error message""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "5.0\\nError: Division by zero\\nError: Invalid input types",
                    "is_hidden": False,
                    "points": 10,
                    "description": "Test division with error handling"
                }
            ],
            "points": 25
        },
        {
            "question_number": 3,
            "title": "Email Validator",
            "question_text": """Create a function to validate email addresses using regular expressions.

Requirements:
- Function name: is_valid_email
- Parameter: email (string)
- Return: True if valid, False otherwise
- Valid format: username@domain.extension
- Username and domain must contain alphanumeric characters, dots, hyphens, underscores
- Extension must be 2-4 letters""",
            "starter_code": """import re

def is_valid_email(email):
    # Your implementation here
    pass

# Test cases
print(is_valid_email("user@example.com"))      # True
print(is_valid_email("invalid.email"))         # False
print(is_valid_email("user@domain.co.uk"))     # True
print(is_valid_email("user@.com"))             # False""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "True\\nFalse\\nTrue\\nFalse",
                    "is_hidden": False,
                    "points": 12,
                    "description": "Validate various email formats"
                }
            ],
            "points": 25
        },
        {
            "question_number": 4,
            "title": "Data Processing Pipeline",
            "question_text": """Process a list of student records and calculate statistics.

Requirements:
- Function name: process_students
- Parameter: students (list of dictionaries with 'name', 'age', 'grades' keys)
- Return dictionary with: 'total_students', 'average_age', 'top_student' (highest average grade)
- Round average_age to 1 decimal place""",
            "starter_code": """def process_students(students):
    # Your implementation here
    pass

# Test data
students = [
    {"name": "Alice", "age": 20, "grades": [85, 90, 78]},
    {"name": "Bob", "age": 22, "grades": [92, 88, 95]},
    {"name": "Charlie", "age": 19, "grades": [76, 82, 80]}
]

result = process_students(students)
print(f"Total: {result['total_students']}")
print(f"Average age: {result['average_age']}")
print(f"Top student: {result['top_student']}")""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "Total: 3\\nAverage age: 20.3\\nTop student: Bob",
                    "is_hidden": False,
                    "points": 15,
                    "description": "Process student data and calculate statistics"
                }
            ],
            "points": 30
        }
    ]
    
    # Create challenges
    for challenge_data in challenges:
        CodingChallenge.objects.create(
            quiz=quiz,
            question_number=challenge_data["question_number"],
            title=challenge_data["title"],
            question_text=challenge_data["question_text"],
            starter_code=challenge_data["starter_code"],
            test_cases=challenge_data["test_cases"],
            points=challenge_data["points"],
            difficulty_rating="intermediate"
        )
    
    print(f"✅ Created Intermediate Python Quiz with {len(challenges)} challenges")
    return quiz

def create_sql_reporting_quiz():
    """Create an SQL quiz focused on reporting and analytics"""
    print("Creating SQL Reporting & Analytics Quiz...")
    
    admin_user = User.objects.filter(is_superuser=True).first()
    
    # Create reporting database schema
    reporting_schema = """
-- Sales Reporting Database
CREATE TABLE regions (
    region_id INTEGER PRIMARY KEY,
    region_name TEXT NOT NULL,
    country TEXT NOT NULL
);

CREATE TABLE sales_reps (
    rep_id INTEGER PRIMARY KEY,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    region_id INTEGER,
    hire_date DATE,
    FOREIGN KEY (region_id) REFERENCES regions(region_id)
);

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    category TEXT NOT NULL,
    unit_price DECIMAL(10,2),
    cost_price DECIMAL(10,2)
);

CREATE TABLE sales (
    sale_id INTEGER PRIMARY KEY,
    rep_id INTEGER,
    product_id INTEGER,
    sale_date DATE,
    quantity INTEGER,
    discount_percent DECIMAL(5,2) DEFAULT 0,
    FOREIGN KEY (rep_id) REFERENCES sales_reps(rep_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

-- Sample Data
INSERT INTO regions VALUES
(1, 'North America', 'USA'),
(2, 'Europe', 'Germany'),
(3, 'Asia Pacific', 'Japan');

INSERT INTO sales_reps VALUES
(1, 'John', 'Smith', 1, '2023-01-15'),
(2, 'Emma', 'Johnson', 1, '2023-02-01'),
(3, 'Hans', 'Mueller', 2, '2023-01-20'),
(4, 'Yuki', 'Tanaka', 3, '2023-03-01');

INSERT INTO products VALUES
(1, 'Laptop Pro', 'Electronics', 1200.00, 800.00),
(2, 'Wireless Mouse', 'Electronics', 25.00, 15.00),
(3, 'Office Chair', 'Furniture', 350.00, 200.00),
(4, 'Desk Lamp', 'Furniture', 45.00, 25.00);

INSERT INTO sales VALUES
(1, 1, 1, '2024-01-15', 5, 5.0),
(2, 1, 2, '2024-01-16', 20, 0.0),
(3, 2, 3, '2024-01-20', 3, 10.0),
(4, 3, 1, '2024-02-01', 2, 0.0),
(5, 3, 4, '2024-02-05', 15, 15.0),
(6, 4, 2, '2024-02-10', 30, 5.0),
(7, 1, 3, '2024-02-15', 4, 8.0),
(8, 2, 1, '2024-03-01', 3, 12.0);
"""
    
    quiz = CodingQuiz.objects.create(
        title="SQL Reporting & Analytics",
        description="Master SQL reporting with real-world scenarios including sales analysis, performance metrics, and business intelligence queries.",
        subject="sql",
        difficulty="medium",
        time_limit=50,
        is_active=True,
        created_by=admin_user,
        database_setup_method="schema_text",
        database_schema=reporting_schema,
    )
    
    challenges = [
        {
            "question_number": 1,
            "title": "Monthly Sales Report",
            "question_text": """Generate a monthly sales report showing total revenue by month.

Requirements:
- Calculate total revenue (quantity × unit_price × (1 - discount_percent/100))
- Group by month (YYYY-MM format)
- Order by month
- Format: month, total_revenue""",
            "starter_code": """SELECT 
    strftime('%Y-%m', s.sale_date) as month,
    -- Calculate total revenue here
FROM sales s
JOIN products p ON s.product_id = p.product_id
-- Complete the query
""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "2024-01,6445.00\\n2024-02,3453.75\\n2024-03,3168.00",
                    "is_hidden": False,
                    "points": 10,
                    "description": "Calculate monthly sales revenue"
                }
            ],
            "points": 20
        },
        {
            "question_number": 2,
            "title": "Top Performing Sales Rep",
            "question_text": """Find the sales representative with the highest total sales amount.

Requirements:
- Include rep name (first_name + last_name), region, and total sales
- Calculate actual sales amount after discounts
- Return only the top performer""",
            "starter_code": """SELECT 
    sr.first_name || ' ' || sr.last_name as rep_name,
    r.region_name,
    -- Calculate total sales
FROM sales_reps sr
-- Add necessary JOINs and calculations
LIMIT 1;""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "John Smith,North America,7813.00",
                    "is_hidden": False,
                    "points": 8,
                    "description": "Find top performing sales rep"
                }
            ],
            "points": 25
        },
        {
            "question_number": 3,
            "title": "Product Profitability Analysis",
            "question_text": """Calculate profit margin for each product category.

Requirements:
- Show category, total_revenue, total_cost, profit_margin_percent
- Profit margin = ((revenue - cost) / revenue) × 100
- Round profit margin to 2 decimal places
- Order by profit margin descending""",
            "starter_code": """SELECT 
    p.category,
    -- Calculate total revenue, cost, and profit margin
    
FROM products p
JOIN sales s ON p.product_id = s.product_id
-- Complete the query
""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "Electronics,61.54\\nFurniture,45.95",
                    "is_hidden": False,
                    "points": 12,
                    "description": "Calculate profit margins by category"
                }
            ],
            "points": 30
        }
    ]
    
    # Create challenges
    for challenge_data in challenges:
        CodingChallenge.objects.create(
            quiz=quiz,
            question_number=challenge_data["question_number"],
            title=challenge_data["title"],
            question_text=challenge_data["question_text"],
            starter_code=challenge_data["starter_code"],
            test_cases=challenge_data["test_cases"],
            points=challenge_data["points"],
            difficulty_rating="intermediate"
        )
    
    print(f"✅ Created SQL Reporting Quiz with {len(challenges)} challenges")
    return quiz

def main():
    """Create intermediate level quizzes"""
    print("🚀 Creating Intermediate Level Quizzes...")
    print("=" * 50)
    
    try:
        python_quiz = create_intermediate_python_quiz()
        sql_quiz = create_sql_reporting_quiz()
        
        print("\n" + "=" * 50)
        print("🎉 SUCCESS! Created 2 Intermediate Quizzes:")
        print(f"   1. {python_quiz.title} - {python_quiz.challenges.count()} challenges")
        print(f"   2. {sql_quiz.title} - {sql_quiz.challenges.count()} challenges")
        print("\n✅ All intermediate quizzes ready for submissions!")
        
        return True
        
    except Exception as e:
        print(f"❌ Error creating quizzes: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = main()
    if success:
        print("\n🎯 Intermediate quizzes are ready to test!")
    else:
        print("\n⚠️ Some issues occurred.")