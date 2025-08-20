# SQL Quiz Database Setup System

## Overview

The DistinctiveAnalytics coding quiz system now includes a comprehensive database initialization system for SQL challenges. This solves the critical issue where SQL quizzes had empty databases, making them unusable for students.

## Features

### Database Setup Methods

1. **Schema Text** (`schema_text`): Define database schema and sample data using SQL commands
2. **Uploaded File** (`uploaded_file`): Upload .sql script or .db/.sqlite database files
3. **Both** (`both`): Combine uploaded file with additional schema text
4. **None** (`none`): No database initialization (default for non-SQL quizzes)

### Supported File Types

- `.sql` - SQL script files with CREATE TABLE, INSERT statements, etc.
- `.db`, `.sqlite`, `.sqlite3` - SQLite database files (planned feature)

## How It Works

### For Quiz Creators

1. **Create SQL Quiz**: In Django admin, create a new CodingQuiz with subject='sql'
2. **Choose Setup Method**: Select how you want to initialize the database
3. **Add Schema/File**: Provide SQL commands or upload files
4. **Create Challenges**: Add coding challenges that work with your database

### For Students

When students run SQL code:

1. System creates temporary SQLite database
2. Executes initialization scripts (schema + sample data)
3. Runs student's SQL code against initialized database
4. Returns properly formatted results

## Admin Interface

### New Fields in CodingQuiz Admin

```
Database Setup (SQL Quizzes Only)
├── Database Setup Method
│   ├── Schema Text - Use text field for SQL commands
│   ├── Uploaded File - Upload .sql or .db files
│   ├── Both - Combine file + additional schema
│   └── None - No database setup
├── Database Schema - SQL commands (CREATE, INSERT, etc.)
└── Database File - Upload .sql/.db files
```

### Field Organization

- **Basic Information**: Title, slug, description, subject, difficulty
- **Quiz Settings**: Time limit, active status
- **Database Setup**: Collapsible section for SQL-specific settings

## Usage Examples

### Example 1: Student Management System

```sql
-- Database Schema Text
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
```

**Challenge Example**: "Write a query to find all students with grade 'A'"
**Student Solution**: `SELECT name FROM students WHERE grade = 'A';`
**Expected Output**:

```
name
----
Alice
Charlie
```

### Example 2: E-commerce System

```sql
-- Database Schema Text
CREATE TABLE products (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    price DECIMAL(10,2),
    category TEXT
);

INSERT INTO products (name, price, category) VALUES
('Laptop', 999.99, 'Electronics'),
('Mouse', 29.99, 'Electronics'),
('Chair', 199.99, 'Furniture');

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    product_id INTEGER,
    quantity INTEGER,
    order_date DATE,
    FOREIGN KEY (product_id) REFERENCES products(id)
);

INSERT INTO orders (product_id, quantity, order_date) VALUES
(1, 2, '2024-01-15'),
(2, 5, '2024-01-16'),
(3, 1, '2024-01-17');
```

**Challenge Example**: "Find total revenue by category"
**Student Solution**:

```sql
SELECT p.category, SUM(p.price * o.quantity) as total_revenue
FROM products p
JOIN orders o ON p.id = o.product_id
GROUP BY p.category;
```

## Technical Implementation

### Model Changes (CodingQuiz)

```python
class CodingQuiz(models.Model):
    # ... existing fields ...

    database_setup_method = models.CharField(
        max_length=20,
        choices=SETUP_METHOD_CHOICES,
        default='none'
    )
    database_schema = models.TextField(
        blank=True,
        help_text="SQL commands to set up database schema and sample data"
    )
    database_file = models.FileField(
        upload_to='quiz_databases/',
        blank=True,
        validators=[FileExtensionValidator(allowed_extensions=['sql', 'db', 'sqlite', 'sqlite3'])]
    )
```

### SafeCodeExecutor Enhancement

```python
def execute_sql_code(self, code: str, quiz=None) -> Dict[str, Any]:
    """Execute SQL code with optional database initialization"""
    # Create temporary SQLite database
    # Initialize with quiz schema if provided
    # Execute student code
    # Return formatted results
```

### Database Initialization Process

1. **Temporary Database**: Create isolated SQLite database for each execution
2. **Schema Setup**: Execute CREATE TABLE statements from schema text
3. **Data Population**: Execute INSERT statements for sample data
4. **File Processing**: Process uploaded .sql files if provided
5. **Student Code**: Execute student's SQL query against initialized database
6. **Cleanup**: Automatically remove temporary database after execution

## Security Features

### Code Safety

- Timeout protection (5-10 seconds max execution time)
- Forbidden operations blocked (DROP DATABASE, TRUNCATE, etc.)
- Isolated execution environment
- Temporary database cleanup

### File Upload Safety

- File extension validation (.sql, .db, .sqlite, .sqlite3 only)
- Size limits enforced by Django settings
- Secure file storage in designated directories

## Sample Schemas

The system includes pre-built sample schemas in `coding_quiz/sample_schemas.py`:

1. **Student Management System** - Students, courses, enrollments
2. **E-commerce System** - Products, orders, customers
3. **Employee System** - Departments, employees, projects
4. **Blog System** - Authors, posts, categories, comments

### Using Sample Schemas

1. Open `coding_quiz/sample_schemas.py`
2. Copy desired schema
3. Paste into "Database Schema" field in admin
4. Set "Database Setup Method" to "Schema Text"

## Best Practices

### For Quiz Creators

1. **Start Simple**: Begin with basic tables and relationships
2. **Meaningful Data**: Use realistic sample data students can relate to
3. **Clear Relationships**: Ensure foreign keys and JOINs make sense
4. **Test Queries**: Verify your schema works with expected challenge solutions
5. **Documentation**: Include comments in SQL to explain complex schemas

### For Database Design

1. **Consistent Naming**: Use clear, consistent table and column names
2. **Appropriate Data Types**: Use INTEGER, TEXT, DATE, DECIMAL as needed
3. **Sample Data Variety**: Include diverse data for comprehensive testing
4. **Referential Integrity**: Set up proper foreign key relationships

### For Challenge Creation

1. **Progressive Difficulty**: Start with simple SELECT, progress to complex JOINs
2. **Clear Instructions**: Specify exact output format expected
3. **Multiple Solutions**: Consider that students might write equivalent queries
4. **Edge Cases**: Include challenges that test boundary conditions

## Migration and Deployment

### Database Migration

```bash
# Create migration for new fields
python manage.py makemigrations coding_quiz

# Apply migration
python manage.py migrate
```

### Required Settings

```python
# settings.py
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
MEDIA_URL = '/media/'

# File upload settings
FILE_UPLOAD_MAX_MEMORY_SIZE = 5242880  # 5MB
DATA_UPLOAD_MAX_MEMORY_SIZE = 5242880  # 5MB
```

## Troubleshooting

### Common Issues

1. **"Schema execution failed"**

   - Check SQL syntax in database_schema field
   - Ensure semicolons separate statements
   - Verify table/column names are valid

2. **"No output from query"**

   - Verify sample data was inserted correctly
   - Check if student query matches expected format
   - Test query manually in database tool

3. **"File upload failed"**
   - Check file extension (.sql, .db, .sqlite, .sqlite3)
   - Verify file size under upload limits
   - Ensure MEDIA_ROOT is properly configured

### Testing Database Setup

Use the provided test script:

```bash
python test_database_setup.py
```

This will:

- Create test quiz with database schema
- Execute sample SQL queries
- Verify database initialization works
- Clean up test data

## Future Enhancements

### Planned Features

1. **Database File Upload**: Full support for .db/.sqlite files
2. **Schema Validation**: Automatic validation of SQL syntax
3. **Query Explanation**: Show execution plans for educational purposes
4. **Performance Metrics**: Track query execution time and optimization tips
5. **Multiple Databases**: Support for PostgreSQL, MySQL (with Docker)

### Advanced Features

1. **Schema Versioning**: Track changes to database schemas
2. **Collaborative Editing**: Allow multiple instructors to edit schemas
3. **Import/Export**: Share database setups between courses
4. **Visual Schema Builder**: GUI for creating database schemas

## Conclusion

The database setup system transforms SQL quizzes from empty, unusable challenges into rich, interactive learning experiences. Students can now practice real SQL queries against properly initialized databases with meaningful sample data.

This system provides flexibility for educators to create diverse SQL challenges while maintaining security and performance through isolated execution environments.
