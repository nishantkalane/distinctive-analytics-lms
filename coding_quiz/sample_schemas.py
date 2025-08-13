"""
Sample database schemas for SQL quizzes

Copy and paste these into the database_schema field when creating SQL quizzes
"""

# Basic Student Management System
STUDENT_SCHEMA = """
CREATE TABLE students (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER,
    grade TEXT,
    email TEXT UNIQUE
);

INSERT INTO students (name, age, grade, email) VALUES 
('Alice Johnson', 20, 'A', 'alice@example.com'),
('Bob Smith', 19, 'B', 'bob@example.com'),
('Charlie Brown', 21, 'A', 'charlie@example.com'),
('Diana Prince', 18, 'C', 'diana@example.com'),
('Eve Adams', 20, 'B', 'eve@example.com');

CREATE TABLE courses (
    id INTEGER PRIMARY KEY,
    course_name TEXT NOT NULL,
    credits INTEGER,
    instructor TEXT
);

INSERT INTO courses (course_name, credits, instructor) VALUES 
('Mathematics', 3, 'Dr. Smith'),
('Physics', 4, 'Dr. Johnson'),
('Chemistry', 3, 'Dr. Brown'),
('Computer Science', 4, 'Dr. Wilson'),
('Biology', 3, 'Dr. Davis');

CREATE TABLE enrollments (
    id INTEGER PRIMARY KEY,
    student_id INTEGER,
    course_id INTEGER,
    enrollment_date DATE,
    FOREIGN KEY (student_id) REFERENCES students(id),
    FOREIGN KEY (course_id) REFERENCES courses(id)
);

INSERT INTO enrollments (student_id, course_id, enrollment_date) VALUES 
(1, 1, '2024-01-15'),
(1, 4, '2024-01-15'),
(2, 2, '2024-01-16'),
(2, 3, '2024-01-16'),
(3, 1, '2024-01-17'),
(3, 2, '2024-01-17'),
(4, 3, '2024-01-18'),
(5, 4, '2024-01-19');
"""

# E-commerce System
ECOMMERCE_SCHEMA = """
CREATE TABLE customers (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE,
    registration_date DATE
);

INSERT INTO customers (name, email, registration_date) VALUES 
('John Doe', 'john@example.com', '2024-01-01'),
('Jane Smith', 'jane@example.com', '2024-01-05'),
('Mike Johnson', 'mike@example.com', '2024-01-10'),
('Sarah Wilson', 'sarah@example.com', '2024-01-15');

CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price DECIMAL(10,2),
    category TEXT,
    stock_quantity INTEGER
);

INSERT INTO products (name, price, category, stock_quantity) VALUES 
('Laptop', 999.99, 'Electronics', 50),
('Mouse', 29.99, 'Electronics', 200),
('Keyboard', 79.99, 'Electronics', 150),
('Chair', 199.99, 'Furniture', 30),
('Desk', 399.99, 'Furniture', 20);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER,
    order_date DATE,
    total_amount DECIMAL(10,2),
    FOREIGN KEY (customer_id) REFERENCES customers(id)
);

INSERT INTO orders (customer_id, order_date, total_amount) VALUES 
(1, '2024-01-20', 1079.98),
(2, '2024-01-21', 29.99),
(3, '2024-01-22', 599.98),
(4, '2024-01-23', 199.99);

CREATE TABLE order_items (
    id INTEGER PRIMARY KEY,
    order_id INTEGER,
    product_id INTEGER,
    quantity INTEGER,
    price DECIMAL(10,2),
    FOREIGN KEY (order_id) REFERENCES orders(id),
    FOREIGN KEY (product_id) REFERENCES products(id)
);

INSERT INTO order_items (order_id, product_id, quantity, price) VALUES 
(1, 1, 1, 999.99),
(1, 3, 1, 79.99),
(2, 2, 1, 29.99),
(3, 4, 1, 199.99),
(3, 5, 1, 399.99),
(4, 4, 1, 199.99);
"""

# Company Employee System
EMPLOYEE_SCHEMA = """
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
    FOREIGN KEY (department_id) REFERENCES departments(id)
);

INSERT INTO projects (name, department_id, budget, start_date, end_date) VALUES 
('Website Redesign', 1, 50000.00, '2024-01-01', '2024-06-30'),
('Marketing Campaign Q1', 2, 25000.00, '2024-01-15', '2024-03-31'),
('Sales Training Program', 3, 15000.00, '2024-02-01', '2024-04-30'),
('Employee Wellness Initiative', 4, 10000.00, '2024-01-01', '2024-12-31');
"""

# Simple Blog System
BLOG_SCHEMA = """
CREATE TABLE authors (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    email TEXT UNIQUE,
    bio TEXT
);

INSERT INTO authors (name, email, bio) VALUES 
('John Writer', 'john@blog.com', 'Tech enthusiast and blogger'),
('Jane Blogger', 'jane@blog.com', 'Lifestyle and travel writer'),
('Mike Coder', 'mike@blog.com', 'Programming tutorials author');

CREATE TABLE categories (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    description TEXT
);

INSERT INTO categories (name, description) VALUES 
('Technology', 'Latest tech trends and reviews'),
('Travel', 'Travel guides and experiences'),
('Programming', 'Coding tutorials and tips'),
('Lifestyle', 'Daily life and wellness tips');

CREATE TABLE posts (
    id INTEGER PRIMARY KEY,
    title TEXT NOT NULL,
    content TEXT,
    author_id INTEGER,
    category_id INTEGER,
    published_date DATE,
    view_count INTEGER DEFAULT 0,
    FOREIGN KEY (author_id) REFERENCES authors(id),
    FOREIGN KEY (category_id) REFERENCES categories(id)
);

INSERT INTO posts (title, content, author_id, category_id, published_date, view_count) VALUES 
('Getting Started with Python', 'Python is a great language...', 3, 3, '2024-01-15', 1250),
('Top 10 Travel Destinations', 'Explore these amazing places...', 2, 2, '2024-01-18', 890),
('Latest Smartphone Review', 'The new flagship phone...', 1, 1, '2024-01-20', 2100),
('Healthy Morning Routine', 'Start your day right...', 2, 4, '2024-01-22', 675),
('JavaScript Best Practices', 'Write better JavaScript code...', 3, 3, '2024-01-25', 1420);

CREATE TABLE comments (
    id INTEGER PRIMARY KEY,
    post_id INTEGER,
    author_name TEXT,
    content TEXT,
    comment_date DATE,
    FOREIGN KEY (post_id) REFERENCES posts(id)
);

INSERT INTO comments (post_id, author_name, content, comment_date) VALUES 
(1, 'Python Fan', 'Great tutorial!', '2024-01-16'),
(1, 'Beginner Coder', 'Very helpful for beginners', '2024-01-17'),
(2, 'Travel Lover', 'Added to my bucket list!', '2024-01-19'),
(3, 'Tech Reviewer', 'Comprehensive review', '2024-01-21'),
(4, 'Health Enthusiast', 'Will try this routine', '2024-01-23');
"""
