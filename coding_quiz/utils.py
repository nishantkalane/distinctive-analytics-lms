import sys
import io
import time
import traceback
import sqlite3
import tempfile
import os
from contextlib import contextmanager
from typing import Dict, Any, Tuple
import threading


class TimeoutException(Exception):
    pass


@contextmanager
def timeout_handler(seconds):
    """Context manager for handling code execution timeout (Windows compatible)"""
    def timeout_function():
        raise TimeoutException("Code execution timed out")
    
    # Use threading.Timer instead of signal for Windows compatibility
    timer = threading.Timer(seconds, timeout_function)
    timer.start()
    
    try:
        yield
    finally:
        timer.cancel()


class SafeCodeExecutor:
    """Safe Python code execution with restrictions"""
    
    # Restricted builtins for security
    ALLOWED_BUILTINS = {
        'abs', 'all', 'any', 'bin', 'bool', 'chr', 'dict', 'divmod',
        'enumerate', 'filter', 'float', 'format', 'hex', 'int', 'len',
        'list', 'map', 'max', 'min', 'oct', 'ord', 'pow', 'print',
        'range', 'reversed', 'round', 'sorted', 'str', 'sum', 'tuple',
        'type', 'zip', 'Exception', 'ValueError', 'TypeError', 'IndexError',
        'KeyError', 'AttributeError'
    }
    
    # Forbidden imports and keywords
    FORBIDDEN_IMPORTS = {
        'os', 'sys', 'subprocess', 'socket', 'urllib', 'requests',
        'pickle', 'eval', 'exec', 'compile', 'open', 'file', '__import__'
    }
    
    def __init__(self, timeout=5):
        self.timeout = timeout
    
    def execute_python_code(self, code: str, test_input: str = "") -> Dict[str, Any]:
        """
        Execute Python code safely with restrictions
        
        Args:
            code: Python code to execute
            test_input: Input data for the code
            
        Returns:
            Dict with execution results
        """
        result = {
            'output': '',
            'error': '',
            'execution_time': 0,
            'success': False
        }
        
        start_time = time.time()
        
        # Store original stdout and stdin
        old_stdout = sys.stdout
        old_stdin = sys.stdin
        
        try:
            # Check for forbidden keywords
            if self._contains_forbidden_code(code):
                result['error'] = "Code contains forbidden operations"
                return result
            
            # Capture stdout
            sys.stdout = captured_output = io.StringIO()
            
            # Set up input if provided
            if test_input:
                sys.stdin = io.StringIO(test_input)
            
            # Create restricted environment
            safe_builtins = {name: __builtins__[name] for name in self.ALLOWED_BUILTINS 
                           if name in __builtins__}
            
            # Safe globals and locals
            safe_globals = {
                '__builtins__': safe_builtins,
                '__name__': '__main__'
            }
            safe_locals = {}
            
            # Execute code with timeout
            try:
                with timeout_handler(self.timeout):
                    exec(code, safe_globals, safe_locals)
                result['success'] = True
            except TimeoutException:
                result['error'] = f"Code execution timed out after {self.timeout} seconds"
            except Exception as e:
                result['error'] = f"{type(e).__name__}: {str(e)}"
                result['error_traceback'] = traceback.format_exc()
            
            # Get output
            result['output'] = captured_output.getvalue()
            
        except Exception as e:
            result['error'] = f"Execution error: {str(e)}"
        
        finally:
            # Restore stdout and stdin
            sys.stdout = old_stdout
            sys.stdin = old_stdin
            result['execution_time'] = time.time() - start_time
        
        return result
    
    def _contains_forbidden_code(self, code: str) -> bool:
        """Check if code contains forbidden operations"""
        code_lower = code.lower()
        
        # Check for forbidden imports
        for forbidden in self.FORBIDDEN_IMPORTS:
            if forbidden in code_lower:
                return True
        
        # Check for dangerous keywords
        dangerous_keywords = ['import os', 'import sys', '__import__', 'eval(', 'exec(']
        for keyword in dangerous_keywords:
            if keyword in code_lower:
                return True
        
        return False
    
    def execute_sql_code(self, code: str, quiz=None) -> Dict[str, Any]:
        """
        Execute SQL code using SQLite database with optional quiz context for initialization
        """
        start_time = time.time()
        result = {
            'output': '',
            'error': '',
            'execution_time': 0,
            'success': False
        }
        
        try:
            with timeout_handler(self.timeout):
                # Check for dangerous operations
                dangerous_keywords = ['drop database', 'drop schema', 'truncate']
                code_lower = code.lower()
                
                for keyword in dangerous_keywords:
                    if keyword in code_lower:
                        result['error'] = f"Operation '{keyword}' not allowed for security reasons"
                        return result
                
                # Create temporary SQLite database
                with tempfile.NamedTemporaryFile(suffix='.db', delete=False) as temp_db:
                    temp_db_path = temp_db.name
                
                try:
                    # Connect to SQLite database
                    conn = sqlite3.connect(temp_db_path)
                    cursor = conn.cursor()
                    
                    # Initialize database if quiz context is provided
                    if quiz:
                        try:
                            self._initialize_quiz_database(cursor, quiz)
                        except Exception as e:
                            result['error'] = f"Database initialization failed: {str(e)}"
                            return result
                    
                    # Split SQL statements and execute them
                    statements = [stmt.strip() for stmt in code.split(';') if stmt.strip()]
                    outputs = []
                    
                    for statement in statements:
                        if not statement:
                            continue
                            
                        statement_lower = statement.lower().strip()
                        
                        # Handle different types of SQL statements
                        if statement_lower.startswith('create database'):
                            # SQLite doesn't support CREATE DATABASE, just acknowledge it
                            outputs.append(f"Database creation acknowledged (SQLite doesn't require explicit database creation)")
                            
                        elif statement_lower.startswith('use '):
                            # SQLite doesn't support USE database, just acknowledge it
                            db_name = statement.split()[-1].replace(';', '')
                            outputs.append(f"Switched to database: {db_name} (SQLite uses single file)")
                            
                        elif (statement_lower.startswith('select') or 
                              statement_lower.startswith('show') or
                              statement_lower.startswith('describe') or
                              statement_lower.startswith('desc')):
                            # Execute SELECT and similar queries
                            try:
                                cursor.execute(statement)
                                rows = cursor.fetchall()
                                
                                if rows:
                                    # Get column names
                                    columns = [description[0] for description in cursor.description]
                                    
                                    # Format output as table
                                    output_lines = []
                                    output_lines.append(' | '.join(columns))
                                    output_lines.append('-' * len(output_lines[0]))
                                    
                                    for row in rows:
                                        output_lines.append(' | '.join(str(cell) for cell in row))
                                    
                                    outputs.append('\n'.join(output_lines))
                                else:
                                    outputs.append("Empty result set")
                                    
                            except sqlite3.Error as e:
                                outputs.append(f"Query error: {str(e)}")
                                
                        else:
                            # Execute other statements (CREATE TABLE, INSERT, UPDATE, DELETE, etc.)
                            try:
                                cursor.execute(statement)
                                
                                # Provide appropriate feedback based on statement type
                                if statement_lower.startswith('insert'):
                                    outputs.append(f"Inserted {cursor.rowcount} row(s)")
                                elif statement_lower.startswith('update'):
                                    outputs.append(f"Updated {cursor.rowcount} row(s)")
                                elif statement_lower.startswith('delete'):
                                    outputs.append(f"Deleted {cursor.rowcount} row(s)")
                                elif statement_lower.startswith('create table'):
                                    outputs.append("Table created successfully")
                                elif statement_lower.startswith('drop table'):
                                    outputs.append("Table dropped successfully")
                                elif statement_lower.startswith('alter table'):
                                    outputs.append("Table altered successfully")
                                elif statement_lower.startswith('create index'):
                                    outputs.append("Index created successfully")
                                else:
                                    outputs.append("Query executed successfully")
                                        
                            except sqlite3.Error as e:
                                outputs.append(f"Error: {str(e)}")
                    
                    # Commit changes
                    conn.commit()
                    
                    # Join all outputs
                    if outputs:
                        result['output'] = '\n'.join(outputs)
                    else:
                        result['output'] = "No output"
                        
                    result['success'] = True
                    
                except sqlite3.Error as e:
                    result['error'] = f"Database error: {str(e)}"
                    
                finally:
                    # Clean up
                    if 'conn' in locals():
                        conn.close()
                    if os.path.exists(temp_db_path):
                        os.unlink(temp_db_path)
                        
        except TimeoutException:
            result['error'] = f"SQL execution timed out after {self.timeout} seconds"
        except Exception as e:
            result['error'] = f"Execution error: {str(e)}"
        
        result['execution_time'] = time.time() - start_time
        return result
    
    def _initialize_quiz_database(self, cursor, quiz):
        """
        Initialize database based on quiz configuration
        """
        if quiz.subject != 'sql':
            return  # Only initialize for SQL quizzes
        
        setup_method = quiz.database_setup_method
        
        if setup_method == 'none':
            return  # No database setup needed
        
        # Handle schema text setup
        if setup_method in ['schema_text', 'both'] and quiz.database_schema:
            try:
                # Execute schema statements
                schema_statements = [stmt.strip() for stmt in quiz.database_schema.split(';') if stmt.strip()]
                for statement in schema_statements:
                    if statement:
                        cursor.execute(statement)
            except Exception as e:
                raise Exception(f"Schema execution failed: {str(e)}")
        
        # Handle file upload setup
        if setup_method in ['uploaded_file', 'both'] and quiz.database_file:
            try:
                import shutil
                from django.conf import settings
                
                file_path = quiz.database_file.path
                file_extension = os.path.splitext(file_path)[1].lower()
                
                if file_extension == '.sql':
                    # Execute SQL script
                    with open(file_path, 'r', encoding='utf-8') as f:
                        sql_content = f.read()
                    
                    sql_statements = [stmt.strip() for stmt in sql_content.split(';') if stmt.strip()]
                    for statement in sql_statements:
                        if statement:
                            cursor.execute(statement)
                
                elif file_extension in ['.db', '.sqlite', '.sqlite3']:
                    # Copy existing database file
                    cursor.close()
                    # We need to copy the database file to our temp location
                    # This is more complex and might need a different approach
                    raise Exception("Database file upload not yet fully implemented. Please use schema text for now.")
                
            except Exception as e:
                raise Exception(f"File setup failed: {str(e)}")


def check_output_match(expected_output: str, actual_output: str, strict: bool = False) -> Tuple[bool, str]:
    """
    Check if actual output matches expected output
    
    Args:
        expected_output: Expected output string
        actual_output: Actual output from code execution
        strict: Whether to do strict comparison (exact match) or flexible
        
    Returns:
        Tuple of (is_match, feedback_message)
    """
    if not expected_output and not actual_output:
        return True, "Both outputs are empty - Match!"
    
    expected_clean = expected_output.strip()
    actual_clean = actual_output.strip()
    
    if strict:
        is_match = expected_clean == actual_clean
        if is_match:
            return True, "Exact match!"
        else:
            return False, f"Expected: '{expected_clean}', Got: '{actual_clean}'"
    else:
        # Flexible matching - remove extra whitespace, case insensitive for some cases
        expected_lines = [line.strip() for line in expected_clean.split('\n') if line.strip()]
        actual_lines = [line.strip() for line in actual_clean.split('\n') if line.strip()]
        
        if expected_lines == actual_lines:
            return True, "Output matches!"
        else:
            return False, f"Expected {len(expected_lines)} line(s), got {len(actual_lines)} line(s)"


# Example usage and test
if __name__ == "__main__":
    executor = SafeCodeExecutor(timeout=3)
    
    # Test safe code
    test_code = """
print("Hello, World!")
for i in range(3):
    print(f"Number: {i}")
"""
    
    result = executor.execute_python_code(test_code)
    print("Safe code result:", result)
    
    # Test unsafe code
    unsafe_code = "import os; os.system('ls')"
    result = executor.execute_python_code(unsafe_code)
    print("Unsafe code result:", result)
