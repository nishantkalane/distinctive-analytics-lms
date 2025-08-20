from django.contrib.auth import get_user_model
from coding_quiz.models import CodingQuiz, CodingChallenge

User = get_user_model()
admin_user = User.objects.filter(is_superuser=True).first()

# Unique Python Quiz
python_quiz = CodingQuiz.objects.create(
    title="Python Functions & Logic Quiz",
    description="Sharpen your Python skills with 5 new easy function and logic challenges.",
    subject="python",
    difficulty="easy",
    time_limit=25,
    is_active=True,
    created_by=admin_user,
)

python_challenges = [
    {
        "title": "Square a Number",
        "question_text": "Write a function that returns the square of a number.",
        "starter_code": "def square(n):\n    # Your code here\n",
        "expected_output": "16",  # Example: square(4)
        "test_input": "4",
        "points": 10,
    },
    {
        "title": "Check Even",
        "question_text": "Write a function that checks if a number is even.",
        "starter_code": "def is_even(n):\n    # Your code here\n",
        "expected_output": "True",  # Example: is_even(6)
        "test_input": "6",
        "points": 10,
    },
    {
        "title": "Sum List Elements",
        "question_text": "Return the sum of all elements in a list.",
        "starter_code": "def sum_list(lst):\n    # Your code here\n",
        "expected_output": "10",  # Example: sum_list([2,3,5])
        "test_input": "[2,3,5]",
        "points": 10,
    },
    {
        "title": "First Character",
        "question_text": "Return the first character of a string.",
        "starter_code": "def first_char(s):\n    # Your code here\n",
        "expected_output": "P",  # Example: first_char('Python')
        "test_input": "Python",
        "points": 10,
    },
    {
        "title": "Multiply Numbers",
        "question_text": "Write a function that multiplies two numbers.",
        "starter_code": "def multiply(a, b):\n    # Your code here\n",
        "expected_output": "20",  # Example: multiply(4,5)
        "test_input": "4,5",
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

# Unique SQL Quiz
sql_schema = """
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT,
    price INTEGER,
    stock INTEGER
);
INSERT INTO products (name, price, stock) VALUES
    ('Pen', 10, 100),
    ('Notebook', 50, 200),
    ('Eraser', 5, 300);
"""

sql_quiz = CodingQuiz.objects.create(
    title="SQL Products Quiz",
    description="Practice SQL with 5 new easy product-related challenges.",
    subject="sql",
    difficulty="easy",
    time_limit=25,
    is_active=True,
    created_by=admin_user,
    database_setup_method="schema_text",
    database_schema=sql_schema,
)

sql_challenges = [
    {
        "title": "Select All Products",
        "question_text": "Write an SQL query to select all products.",
        "starter_code": "SELECT * FROM products;",
        "expected_output": "id | name | price | stock\n-------------------------\n1 | Pen | 10 | 100\n2 | Notebook | 50 | 200\n3 | Eraser | 5 | 300",
        "points": 10,
    },
    {
        "title": "Count Products",
        "question_text": "Write an SQL query to count the number of products.",
        "starter_code": "SELECT COUNT(*) FROM products;",
        "expected_output": "COUNT(*)\n--------\n3",
        "points": 10,
    },
    {
        "title": "Most Expensive Product",
        "question_text": "Write an SQL query to find the product with the highest price.",
        "starter_code": "SELECT name FROM products ORDER BY price DESC LIMIT 1;",
        "expected_output": "name\n-----\nNotebook",
        "points": 10,
    },
    {
        "title": "Total Stock",
        "question_text": "Write an SQL query to calculate the total stock of all products.",
        "starter_code": "SELECT SUM(stock) FROM products;",
        "expected_output": "SUM(stock)\n----------\n600",
        "points": 10,
    },
    {
        "title": "Products Cheaper Than 20",
        "question_text": "Write an SQL query to select products with price less than 20.",
        "starter_code": "SELECT name FROM products WHERE price < 20;",
        "expected_output": "name\n-----\nPen\nEraser",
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

print("Unique sample quizzes created successfully.")
