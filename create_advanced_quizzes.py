#!/usr/bin/env python3
"""
Create Advanced Python and SQL Quizzes
This script creates comprehensive quizzes with proper test cases for smooth submissions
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

from django.contrib.auth import get_user_model
from coding_quiz.models import CodingQuiz, CodingChallenge

User = get_user_model()

def create_advanced_python_quiz():
    """Create an advanced Python programming quiz"""
    print("Creating Advanced Python Programming Quiz...")
    
    # Get admin user
    admin_user = User.objects.filter(is_superuser=True).first()
    if not admin_user:
        print("No admin user found. Creating one...")
        admin_user = User.objects.create_superuser(
            username='admin_quiz', 
            email='admin@distinctiveanalytics.com', 
            password='admin123'
        )
    
    # Create the quiz
    quiz = CodingQuiz.objects.create(
        title="Advanced Python Programming Challenges",
        description="Master Python with advanced data structures, algorithms, and object-oriented programming concepts. Test your skills with real-world programming scenarios.",
        subject="python",
        difficulty="hard",
        time_limit=90,  # 90 minutes for advanced challenges
        is_active=True,
        created_by=admin_user,
    )
    
    # Advanced Python challenges with comprehensive test cases
    challenges = [
        {
            "question_number": 1,
            "title": "Custom Iterator Class",
            "question_text": """Create a custom iterator class called 'CountDown' that takes a number and counts down to zero.

Requirements:
- Implement __iter__ and __next__ methods
- Should raise StopIteration when reaching zero
- Usage: for i in CountDown(3): print(i)  # Should print 3, 2, 1""",
            "starter_code": """class CountDown:
    def __init__(self, start):
        # Initialize the countdown
        pass
    
    def __iter__(self):
        # Return the iterator object
        pass
    
    def __next__(self):
        # Return the next value or raise StopIteration
        pass

# Test your implementation
countdown = CountDown(3)
for i in countdown:
    print(i)""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "3\\n2\\n1",
                    "is_hidden": False,
                    "points": 5,
                    "description": "Basic countdown from 3 to 1"
                },
                {
                    "input": "",
                    "expected_output": "5\\n4\\n3\\n2\\n1",
                    "is_hidden": True,
                    "points": 5,
                    "description": "Countdown from 5 to 1"
                }
            ],
            "points": 20
        },
        {
            "question_number": 2,
            "title": "Dictionary Merge and Filter",
            "question_text": """Create a function that merges multiple dictionaries and filters the result.

Requirements:
- Function name: merge_and_filter
- Parameters: *dicts, min_value=0
- Merge all dictionaries (later values override earlier ones)
- Filter out key-value pairs where value < min_value
- Return the filtered merged dictionary""",
            "starter_code": """def merge_and_filter(*dicts, min_value=0):
    # Your implementation here
    pass

# Test your function
dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': -1}
dict3 = {'d': 5, 'a': 0}

result = merge_and_filter(dict1, dict2, dict3, min_value=1)
print(sorted(result.items()))""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "[('b', 3), ('d', 5)]",
                    "is_hidden": False,
                    "points": 8,
                    "description": "Basic merge and filter with min_value=1"
                },
                {
                    "input": "",
                    "expected_output": "[('a', 0), ('b', 3), ('c', -1), ('d', 5)]",
                    "is_hidden": True,
                    "points": 7,
                    "description": "Merge without filtering (min_value=default)"
                }
            ],
            "points": 25
        },
        {
            "question_number": 3,
            "title": "Fibonacci Generator with Memoization",
            "question_text": """Create a Fibonacci sequence generator with memoization for efficient computation.

Requirements:
- Function name: fibonacci_memo
- Use memoization to cache results
- Should handle large numbers efficiently
- Return the nth Fibonacci number (0-indexed)""",
            "starter_code": """def fibonacci_memo(n, memo={}):
    # Implement Fibonacci with memoization
    pass

# Test your function
print(fibonacci_memo(10))  # Should print 55
print(fibonacci_memo(15))  # Should print 610""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "55\\n610",
                    "is_hidden": False,
                    "points": 10,
                    "description": "Basic Fibonacci calculations"
                },
                {
                    "input": "",
                    "expected_output": "6765",
                    "is_hidden": True,
                    "points": 10,
                    "description": "Larger Fibonacci number (20th)"
                }
            ],
            "points": 30
        },
        {
            "question_number": 4,
            "title": "Class Inheritance and Polymorphism",
            "question_text": """Create a class hierarchy for geometric shapes with area calculations.

Requirements:
- Base class: Shape (abstract with area method)
- Derived classes: Rectangle, Circle
- Each should implement area() method
- Rectangle: area = width * height
- Circle: area = π * radius² (use 3.14159 for π)""",
            "starter_code": """import math

class Shape:
    def area(self):
        # Abstract method - should be overridden
        raise NotImplementedError("Subclasses must implement area method")

class Rectangle(Shape):
    def __init__(self, width, height):
        # Initialize rectangle
        pass
    
    def area(self):
        # Calculate rectangle area
        pass

class Circle(Shape):
    def __init__(self, radius):
        # Initialize circle
        pass
    
    def area(self):
        # Calculate circle area (use 3.14159 for π)
        pass

# Test your implementation
rect = Rectangle(5, 4)
circle = Circle(3)
print(f"Rectangle area: {rect.area()}")
print(f"Circle area: {circle.area():.5f}")""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "Rectangle area: 20\\nCircle area: 28.27431",
                    "is_hidden": False,
                    "points": 12,
                    "description": "Basic shape area calculations"
                },
                {
                    "input": "",
                    "expected_output": "50.26535",
                    "is_hidden": True,
                    "points": 8,
                    "description": "Circle with radius 4"
                }
            ],
            "points": 25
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
            difficulty_rating="advanced"
        )
    
    print(f"✅ Created Advanced Python Quiz with {len(challenges)} challenges")
    return quiz

def create_comprehensive_sql_quiz():
    """Create a comprehensive SQL quiz with complex queries"""
    print("Creating Comprehensive SQL Database Quiz...")
    
    admin_user = User.objects.filter(is_superuser=True).first()
    
    # Enhanced database schema for complex SQL operations
    database_schema = """
-- E-commerce Database Schema
CREATE TABLE categories (
    category_id INTEGER PRIMARY KEY,
    category_name TEXT NOT NULL,
    parent_category_id INTEGER,
    FOREIGN KEY (parent_category_id) REFERENCES categories(category_id)
);

CREATE TABLE products (
    product_id INTEGER PRIMARY KEY,
    product_name TEXT NOT NULL,
    category_id INTEGER,
    price DECIMAL(10,2),
    stock_quantity INTEGER,
    created_date DATE,
    FOREIGN KEY (category_id) REFERENCES categories(category_id)
);

CREATE TABLE customers (
    customer_id INTEGER PRIMARY KEY,
    first_name TEXT NOT NULL,
    last_name TEXT NOT NULL,
    email TEXT UNIQUE,
    registration_date DATE,
    city TEXT,
    country TEXT
);

CREATE TABLE orders (
    order_id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date DATE,
    total_amount DECIMAL(10,2),
    status TEXT,
    FOREIGN KEY (customer_id) REFERENCES customers(customer_id)
);

CREATE TABLE order_items (
    order_item_id INTEGER PRIMARY KEY,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    unit_price DECIMAL(10,2),
    FOREIGN KEY (order_id) REFERENCES orders(order_id),
    FOREIGN KEY (product_id) REFERENCES products(product_id)
);

-- Sample Data
INSERT INTO categories VALUES 
(1, 'Electronics', NULL),
(2, 'Clothing', NULL),
(3, 'Laptops', 1),
(4, 'Smartphones', 1),
(5, 'Men Clothing', 2),
(6, 'Women Clothing', 2);

INSERT INTO products VALUES
(1, 'Gaming Laptop Pro', 3, 1299.99, 15, '2024-01-15'),
(2, 'Smartphone X', 4, 799.99, 25, '2024-02-01'),
(3, 'Business Shirt', 5, 49.99, 100, '2024-01-10'),
(4, 'Summer Dress', 6, 79.99, 50, '2024-03-01'),
(5, 'Wireless Headphones', 1, 149.99, 30, '2024-02-15'),
(6, 'Office Chair', 1, 299.99, 20, '2024-01-20');

INSERT INTO customers VALUES
(1, 'John', 'Smith', 'john.smith@email.com', '2024-01-01', 'New York', 'USA'),
(2, 'Emma', 'Johnson', 'emma.j@email.com', '2024-01-15', 'London', 'UK'),
(3, 'Carlos', 'Rodriguez', 'carlos.r@email.com', '2024-02-01', 'Madrid', 'Spain'),
(4, 'Lisa', 'Chen', 'lisa.chen@email.com', '2024-02-10', 'Toronto', 'Canada'),
(5, 'Ahmed', 'Hassan', 'ahmed.h@email.com', '2024-01-20', 'Dubai', 'UAE');

INSERT INTO orders VALUES
(1, 1, '2024-03-01', 1449.98, 'completed'),
(2, 2, '2024-03-05', 229.98, 'completed'),
(3, 3, '2024-03-10', 1299.99, 'pending'),
(4, 1, '2024-03-15', 379.98, 'shipped'),
(5, 4, '2024-03-20', 149.99, 'completed');

INSERT INTO order_items VALUES
(1, 1, 1, 1, 1299.99),
(2, 1, 5, 1, 149.99),
(3, 2, 3, 2, 49.99),
(4, 2, 4, 1, 79.99),
(5, 2, 5, 1, 149.99),
(6, 3, 1, 1, 1299.99),
(7, 4, 6, 1, 299.99),
(8, 4, 3, 1, 49.99),
(9, 4, 4, 1, 79.99),
(10, 5, 5, 1, 149.99);
"""
    
    quiz = CodingQuiz.objects.create(
        title="Advanced SQL Database Queries",
        description="Master complex SQL operations including JOINs, subqueries, window functions, and data analysis. Work with a realistic e-commerce database.",
        subject="sql",
        difficulty="hard",
        time_limit=75,
        is_active=True,
        created_by=admin_user,
        database_setup_method="schema_text",
        database_schema=database_schema,
    )
    
    challenges = [
        {
            "question_number": 1,
            "title": "Complex JOIN with Aggregation",
            "question_text": """Find the total revenue generated by each product category.

Requirements:
- Include category name and total revenue
- Use appropriate JOINs between categories, products, and order_items
- Order by total revenue (highest first)
- Format: category_name, total_revenue""",
            "starter_code": """SELECT c.category_name, 
       SUM(oi.quantity * oi.unit_price) as total_revenue
FROM categories c
-- Complete the query
""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "Electronics,1749.96\\nClothing,259.97\\nLaptops,2599.98",
                    "is_hidden": False,
                    "points": 10,
                    "description": "Calculate total revenue by category"
                }
            ],
            "points": 25
        },
        {
            "question_number": 2,
            "title": "Subquery with EXISTS",
            "question_text": """Find all customers who have placed orders with a total amount greater than $1000.

Requirements:
- Use EXISTS with a subquery
- Return customer first name, last name, and email
- Order by last name""",
            "starter_code": """SELECT c.first_name, c.last_name, c.email
FROM customers c
WHERE EXISTS (
    -- Complete the subquery
);""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "Carlos,Rodriguez,carlos.r@email.com\\nJohn,Smith,john.smith@email.com",
                    "is_hidden": False,
                    "points": 8,
                    "description": "Find customers with orders > $1000"
                }
            ],
            "points": 20
        },
        {
            "question_number": 3,
            "title": "Window Function - Running Total",
            "question_text": """Calculate the running total of order amounts for each customer, ordered by order date.

Requirements:
- Use window functions
- Include customer_id, order_date, total_amount, and running_total
- Order by customer_id, then order_date""",
            "starter_code": """SELECT customer_id, 
       order_date,
       total_amount,
       -- Add window function for running total
       
FROM orders
ORDER BY customer_id, order_date;""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "1,2024-03-01,1449.98,1449.98\\n1,2024-03-15,379.98,1829.96\\n2,2024-03-05,229.98,229.98\\n3,2024-03-10,1299.99,1299.99\\n4,2024-03-20,149.99,149.99",
                    "is_hidden": False,
                    "points": 12,
                    "description": "Calculate running totals by customer"
                }
            ],
            "points": 30
        },
        {
            "question_number": 4,
            "title": "Common Table Expression (CTE)",
            "question_text": """Use a CTE to find the top 2 customers by total spending and their average order value.

Requirements:
- Create a CTE to calculate total spending per customer
- Find top 2 customers by total spending
- Calculate their average order value
- Return: first_name, last_name, total_spent, avg_order_value""",
            "starter_code": """WITH customer_spending AS (
    -- Define your CTE here
    
)
SELECT 
    -- Complete the main query
    
FROM customer_spending cs
-- Add appropriate conditions and ordering
LIMIT 2;""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "John,Smith,1829.96,914.98\\nCarlos,Rodriguez,1299.99,1299.99",
                    "is_hidden": False,
                    "points": 15,
                    "description": "Top 2 customers by spending with avg order value"
                }
            ],
            "points": 35
        },
        {
            "question_number": 5,
            "title": "Advanced Analytics Query",
            "question_text": """Create a comprehensive sales report showing monthly sales performance.

Requirements:
- Group by year and month of order_date
- Include: year, month, total_orders, total_revenue, avg_order_value
- Only include completed orders
- Order by year, month""",
            "starter_code": """SELECT 
    strftime('%Y', order_date) as year,
    strftime('%m', order_date) as month,
    -- Add your calculations here
    
FROM orders
WHERE status = 'completed'
-- Complete the query
""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "2024,03,3,1829.95,609.98",
                    "is_hidden": False,
                    "points": 10,
                    "description": "Monthly sales performance report"
                }
            ],
            "points": 25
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
            difficulty_rating="advanced"
        )
    
    print(f"✅ Created Comprehensive SQL Quiz with {len(challenges)} challenges")
    return quiz

def create_python_data_structures_quiz():
    """Create a Python quiz focused on data structures and algorithms"""
    print("Creating Python Data Structures & Algorithms Quiz...")
    
    admin_user = User.objects.filter(is_superuser=True).first()
    
    quiz = CodingQuiz.objects.create(
        title="Python Data Structures & Algorithms",
        description="Test your knowledge of Python data structures, algorithms, and problem-solving techniques. Perfect for technical interviews and competitive programming.",
        subject="python",
        difficulty="medium",
        time_limit=60,
        is_active=True,
        created_by=admin_user,
    )
    
    challenges = [
        {
            "question_number": 1,
            "title": "Two Sum Problem",
            "question_text": """Given an array of integers and a target sum, return the indices of two numbers that add up to the target.

Requirements:
- Function name: two_sum
- Parameters: nums (list), target (int)  
- Return: list of two indices
- Assume exactly one solution exists""",
            "starter_code": """def two_sum(nums, target):
    # Your implementation here
    pass

# Test cases
print(two_sum([2, 7, 11, 15], 9))  # Should return [0, 1]
print(two_sum([3, 2, 4], 6))       # Should return [1, 2]""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "[0, 1]\\n[1, 2]",
                    "is_hidden": False,
                    "points": 10,
                    "description": "Basic two sum test cases"
                }
            ],
            "points": 20
        },
        {
            "question_number": 2,
            "title": "Valid Parentheses",
            "question_text": """Determine if a string of brackets is valid (properly opened and closed).

Requirements:
- Function name: is_valid_parentheses
- Handle: (), [], {}
- Return True if valid, False otherwise""",
            "starter_code": """def is_valid_parentheses(s):
    # Your implementation here
    pass

# Test cases
print(is_valid_parentheses("()[]{}"))   # True
print(is_valid_parentheses("([)]"))     # False
print(is_valid_parentheses("{[]}"))     # True""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "True\\nFalse\\nTrue",
                    "is_hidden": False,
                    "points": 10,
                    "description": "Parentheses validation test cases"
                }
            ],
            "points": 25
        },
        {
            "question_number": 3,
            "title": "Binary Search Implementation",
            "question_text": """Implement binary search algorithm for a sorted array.

Requirements:
- Function name: binary_search
- Parameters: arr (sorted list), target (int)
- Return: index of target or -1 if not found
- Use iterative approach""",
            "starter_code": """def binary_search(arr, target):
    # Your implementation here
    pass

# Test cases
arr = [1, 3, 5, 7, 9, 11, 13, 15]
print(binary_search(arr, 7))   # Should return 3
print(binary_search(arr, 4))   # Should return -1""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "3\\n-1",
                    "is_hidden": False,
                    "points": 10,
                    "description": "Binary search test cases"
                }
            ],
            "points": 20
        },
        {
            "question_number": 4,
            "title": "Linked List Reversal",
            "question_text": """Implement a simple linked list and a function to reverse it.

Requirements:
- Class: ListNode with val and next attributes
- Function: reverse_linked_list
- Return the new head of the reversed list""",
            "starter_code": """class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

def reverse_linked_list(head):
    # Your implementation here
    pass

def print_list(head):
    result = []
    current = head
    while current:
        result.append(str(current.val))
        current = current.next
    return "->".join(result)

# Test case
head = ListNode(1, ListNode(2, ListNode(3, ListNode(4))))
print("Original:", print_list(head))
reversed_head = reverse_linked_list(head)
print("Reversed:", print_list(reversed_head))""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "Original: 1->2->3->4\\nReversed: 4->3->2->1",
                    "is_hidden": False,
                    "points": 15,
                    "description": "Linked list reversal test"
                }
            ],
            "points": 30
        },
        {
            "question_number": 5,
            "title": "LRU Cache Implementation",
            "question_text": """Implement a Least Recently Used (LRU) cache with get and put operations.

Requirements:
- Class: LRUCache
- Constructor: LRUCache(capacity)
- Methods: get(key), put(key, value)
- Both operations should run in O(1) time""",
            "starter_code": """class LRUCache:
    def __init__(self, capacity):
        # Your implementation here
        pass
    
    def get(self, key):
        # Your implementation here
        pass
    
    def put(self, key, value):
        # Your implementation here
        pass

# Test case
cache = LRUCache(2)
cache.put(1, 1)
cache.put(2, 2)
print(cache.get(1))     # Returns 1
cache.put(3, 3)         # Evicts key 2
print(cache.get(2))     # Returns -1 (not found)
print(cache.get(3))     # Returns 3""",
            "test_cases": [
                {
                    "input": "",
                    "expected_output": "1\\n-1\\n3",
                    "is_hidden": False,
                    "points": 20,
                    "description": "LRU Cache functionality test"
                }
            ],
            "points": 35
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
    
    print(f"✅ Created Python Data Structures Quiz with {len(challenges)} challenges")
    return quiz

def main():
    """Create all advanced quizzes"""
    print("🚀 Creating Advanced Python and SQL Quizzes...")
    print("=" * 60)
    
    try:
        # Create quizzes
        python_advanced = create_advanced_python_quiz()
        sql_advanced = create_comprehensive_sql_quiz()
        python_ds = create_python_data_structures_quiz()
        
        print("\n" + "=" * 60)
        print("🎉 SUCCESS! Created 3 Advanced Quizzes:")
        print(f"   1. {python_advanced.title} - {python_advanced.challenges.count()} challenges")
        print(f"   2. {sql_advanced.title} - {sql_advanced.challenges.count()} challenges")
        print(f"   3. {python_ds.title} - {python_ds.challenges.count()} challenges")
        print("\n✅ All quizzes are ready for smooth submissions!")
        print("🔗 Access them at: http://127.0.0.1:8000/en/coding-quiz/")
        
        return True
        
    except Exception as e:
        print(f"❌ Error creating quizzes: {e}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == "__main__":
    success = main()
    if success:
        print("\n🎯 Ready to test the new quizzes!")
    else:
        print("\n⚠️ Some issues occurred. Check the errors above.")