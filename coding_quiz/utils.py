import sys
import io
import time
import traceback
import sqlite3
import tempfile
import os
from contextlib import contextmanager
from typing import Dict, Any, Tuple, Optional
import threading
from core.security import InputSanitizer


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
                    # Handle single-line function definitions by converting semicolons to newlines
                    processed_code = self._preprocess_code(code)
                    exec(processed_code, safe_globals, safe_locals)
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
    
    def execute_multiple_test_cases(self, code: str, test_cases: list, language: str = 'python') -> Dict[str, Any]:
        """
        Execute code against multiple test cases and return detailed results
        
        Args:
            code: User's code to execute
            test_cases: List of test case dicts with structure:
                {
                    'input': str,
                    'expected_output': str,
                    'is_hidden': bool,
                    'points': int,
                    'description': str
                }
            language: Programming language ('python', 'sql', 'javascript')
            
        Returns:
            Dict with overall results and per-test-case details
        """
        overall_result = {
            'success': True,
            'total_score': 0,
            'max_score': 0,
            'passed_cases': 0,
            'total_cases': len(test_cases),
            'test_results': [],
            'execution_time': 0,
            'memory_usage': 0,
            'overall_feedback': ''
        }
        
        start_time = time.time()
        
        for i, test_case in enumerate(test_cases):
            # Handle both old format ('output') and new format ('expected_output')
            expected_output = test_case.get('expected_output') or test_case.get('output', '')
            
            case_result = {
                'case_number': i + 1,
                'description': test_case.get('description', f'Test case {i + 1}'),
                'input': test_case.get('input', '') if not test_case.get('is_hidden', False) else 'Hidden',
                'expected_output': expected_output if not test_case.get('is_hidden', False) else 'Hidden',
                'actual_output': '',
                'passed': False,
                'points_earned': 0,
                'max_points': test_case.get('points', 1),
                'execution_time': 0,
                'error': '',
                'is_hidden': test_case.get('is_hidden', False)
            }
            
            # Execute single test case
            if language == 'python':
                exec_result = self.execute_python_code(code, test_case.get('input', ''))
            elif language == 'sql':
                exec_result = self.execute_sql_code(code, expected_output, test_case)
            elif language == 'javascript':
                exec_result = self.execute_javascript_code(code, test_case.get('input', ''))
            else:
                exec_result = {'success': False, 'error': f'Language {language} not supported yet', 'output': ''}
            
            case_result['execution_time'] = exec_result.get('execution_time', 0)
            case_result['actual_output'] = exec_result.get('output', '')
            case_result['error'] = exec_result.get('error', '')
            
            # Check if test case passed
            if exec_result.get('success', False) and not exec_result.get('error'):
                is_correct, feedback = check_output_match(
                    expected_output,
                    exec_result.get('output', '')
                )
                case_result['passed'] = is_correct
                if is_correct:
                    case_result['points_earned'] = case_result['max_points']
                    overall_result['passed_cases'] += 1
            
            overall_result['test_results'].append(case_result)
            overall_result['total_score'] += case_result['points_earned']
            overall_result['max_score'] += case_result['max_points']
            overall_result['execution_time'] += case_result['execution_time']
        
        # Calculate overall success
        overall_result['success'] = overall_result['passed_cases'] > 0
        overall_result['execution_time'] = time.time() - start_time
        
        # Generate feedback
        if overall_result['passed_cases'] == overall_result['total_cases']:
            overall_result['overall_feedback'] = f"🎉 All test cases passed! Perfect solution."
        elif overall_result['passed_cases'] > 0:
            overall_result['overall_feedback'] = f"✅ {overall_result['passed_cases']}/{overall_result['total_cases']} test cases passed. Keep improving!"
        else:
            overall_result['overall_feedback'] = f"❌ No test cases passed. Review your solution."
        
        return overall_result
    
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
    
    def _preprocess_code(self, code: str) -> str:
        """
        Preprocess Python code to handle single-line statements properly
        
        Args:
            code: Raw Python code that may contain semicolon-separated statements
            
        Returns:
            Processed code with proper line breaks
        """
        # Handle semicolon-separated statements on a single line
        lines = code.split('\n')
        processed_lines = []
        
        for line in lines:
            # Skip empty lines and comments
            stripped_line = line.strip()
            if not stripped_line or stripped_line.startswith('#'):
                processed_lines.append(line)
                continue
            
            # Check if line contains semicolons (but not in strings)
            if ';' in line:
                # Simple check: split by semicolon and rejoin with newlines
                # This handles most basic cases like "def func(): return x; print(func())"
                parts = []
                current_part = ""
                in_string = False
                quote_char = None
                
                i = 0
                while i < len(line):
                    char = line[i]
                    
                    # Handle string literals
                    if char in ['"', "'"] and (i == 0 or line[i-1] != '\\'):
                        if not in_string:
                            in_string = True
                            quote_char = char
                        elif char == quote_char:
                            in_string = False
                            quote_char = None
                    
                    # Handle semicolons outside of strings
                    elif char == ';' and not in_string:
                        # Add current part if not empty
                        if current_part.strip():
                            parts.append(current_part.strip())
                        current_part = ""
                        i += 1
                        continue
                    
                    current_part += char
                    i += 1
                
                # Add remaining part
                if current_part.strip():
                    parts.append(current_part.strip())
                
                # Add all parts as separate lines
                processed_lines.extend(parts)
            else:
                processed_lines.append(line)
        
        return '\n'.join(processed_lines)
    
    def execute_javascript_code(self, code: str, test_input: str = "") -> Dict[str, Any]:
        """
        Execute JavaScript code using Node.js (if available)
        
        Args:
            code: JavaScript code to execute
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
        
        try:
            import subprocess
            
            # Check for forbidden operations
            if self._contains_forbidden_js_code(code):
                result['error'] = "Code contains forbidden operations"
                return result
            
            # Create temporary JavaScript file
            with tempfile.NamedTemporaryFile(mode='w', suffix='.js', delete=False) as temp_file:
                # Add input handling if provided
                if test_input:
                    # Simple input handling for JavaScript
                    js_code = f"""
const input = `{test_input}`;
const inputLines = input.trim().split('\\n');
let inputIndex = 0;

function readline() {{
    return inputIndex < inputLines.length ? inputLines[inputIndex++] : '';
}}

{code}
"""
                else:
                    js_code = code
                
                temp_file.write(js_code)
                temp_file_path = temp_file.name
            
            # Execute JavaScript using Node.js
            try:
                process = subprocess.run(
                    ['node', temp_file_path],
                    capture_output=True,
                    text=True,
                    timeout=self.timeout
                )
                
                result['output'] = process.stdout
                if process.stderr:
                    result['error'] = process.stderr
                
                if process.returncode == 0:
                    result['success'] = True
                else:
                    result['error'] = result['error'] or f"Process exited with code {process.returncode}"
                    
            except subprocess.TimeoutExpired:
                result['error'] = f"JavaScript execution timed out after {self.timeout} seconds"
            except FileNotFoundError:
                result['error'] = "Node.js not found. Please install Node.js to run JavaScript code."
            except Exception as e:
                result['error'] = f"JavaScript execution error: {str(e)}"
                
        except Exception as e:
            result['error'] = f"Setup error: {str(e)}"
        finally:
            # Clean up temporary file
            try:
                if 'temp_file_path' in locals():
                    os.unlink(temp_file_path)
            except:
                pass
            result['execution_time'] = time.time() - start_time
        
        return result
    
    def _contains_forbidden_js_code(self, code: str) -> bool:
        """Check if JavaScript code contains forbidden operations"""
        code_lower = code.lower()
        
        # Forbidden JavaScript operations
        forbidden_patterns = [
            'require(', 'import ', 'eval(', 'function()', 'settimeout', 'setinterval',
            'process.', 'global.', '__dirname', '__filename', 'module.',
            'fs.', 'path.', 'os.', 'child_process', 'cluster', 'crypto',
            'http.', 'https.', 'net.', 'dgram.', 'dns.', 'url.',
            'querystring.', 'readline.', 'stream.', 'util.', 'vm.',
            'worker_threads', 'async_hooks', 'buffer.', 'events.',
            'console.log', 'console.error', 'console.warn'  # Allow only basic console methods
        ]
        
        # Allow console.log but restrict others
        if 'console.' in code_lower:
            allowed_console = ['console.log(', 'console.error(', 'console.warn(']
            has_allowed = any(allowed in code_lower for allowed in allowed_console)
            has_forbidden = any(forbidden in code_lower for forbidden in ['console.'] if forbidden not in allowed_console)
            if has_forbidden and not has_allowed:
                return True
        
        for pattern in forbidden_patterns[:-3]:  # Exclude console methods from this check
            if pattern in code_lower:
                return True
        
        return False
    
    def execute_sql_code(self, code: str, expected_output: Optional[str] = None, test_case: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Execute SQL code against practice database tables
        
        Args:
            code: SQL code to execute
            expected_output: Expected result (row count or specific output)
            test_case: Test case with validation criteria
            
        Returns:
            Dict with execution results
        """
        from django.db import connection
        
        start_time = time.time()
        result = {
            'output': '',
            'error': '',
            'execution_time': 0,
            'success': False
        }
        
        # Security checks
        try:
            code = InputSanitizer.sanitize_code(code, 'sql')
        except ValueError as e:
            result['error'] = str(e)
            result['execution_time'] = time.time() - start_time
            return result
            
        if self._contains_forbidden_code(code):
            result['error'] = 'Code contains forbidden operations'
            result['execution_time'] = time.time() - start_time
            return result
        
        try:
            with connection.cursor() as cursor:
                # Execute the SQL query
                cursor.execute(code)
                
                # Clean the code to find the actual SQL statement (ignore comments)
                clean_code = ''
                for line in code.split('\n'):
                    line = line.strip()
                    if line and not line.startswith('--'):
                        clean_code += line + ' '
                
                clean_code = clean_code.strip()
                
                # Handle different types of SQL statements
                if clean_code.upper().startswith('SELECT'):
                    # For SELECT queries, fetch results and count rows
                    rows = cursor.fetchall()
                    row_count = len(rows)
                    
                    # Check against expected output
                    if expected_output:
                        if expected_output.endswith('rows returned'):
                            # Expected format: "X rows returned"
                            expected_count = int(expected_output.split()[0])
                            if row_count == expected_count:
                                result['success'] = True
                                result['output'] = f"{row_count} rows returned"
                            else:
                                result['success'] = False
                                result['output'] = f"{row_count} rows returned (expected {expected_count})"
                        elif expected_output.isdigit():
                            # Expected exact number (for COUNT queries)
                            if row_count == 1 and len(rows[0]) == 1:
                                actual_value = str(rows[0][0])
                                if actual_value == expected_output:
                                    result['success'] = True
                                    result['output'] = actual_value
                                else:
                                    result['success'] = False
                                    result['output'] = f"{actual_value} (expected {expected_output})"
                            else:
                                result['success'] = False
                                result['output'] = f"Unexpected result format"
                        else:
                            # Default success for valid SELECT queries
                            result['success'] = True
                            result['output'] = f"{row_count} rows returned"
                    else:
                        # No specific expectation, just successful execution
                        result['success'] = True
                        result['output'] = f"{row_count} rows returned"
                        
                else:
                    # For non-SELECT queries (INSERT, UPDATE, DELETE, etc.)
                    affected_rows = cursor.rowcount
                    result['success'] = True
                    result['output'] = f"Query executed successfully. {affected_rows} rows affected."
                
        except Exception as e:
            result['error'] = str(e)
            result['output'] = f"❌ SQL Error: {str(e)}"
            result['success'] = False
        
        result['execution_time'] = time.time() - start_time
        return result
    
    def _initialize_quiz_database(self, cursor, quiz):
        """Initialize database with quiz-specific schema and data"""
        try:
            # Execute schema from database_schema field
            if quiz.database_schema:
                schema_statements = [stmt.strip() for stmt in quiz.database_schema.split(';') if stmt.strip()]
                for statement in schema_statements:
                    if statement:
                        cursor.execute(statement)
            
            # Load data from database_file if exists
            if quiz.database_file:
                file_path = quiz.database_file.path
                if file_path.endswith('.sql'):
                    with open(file_path, 'r') as f:
                        sql_content = f.read()
                        sql_statements = [stmt.strip() for stmt in sql_content.split(';') if stmt.strip()]
                        for statement in sql_statements:
                            if statement:
                                cursor.execute(statement)
                elif file_path.endswith(('.db', '.sqlite', '.sqlite3')):
                    # For SQLite database files, we would need to copy tables
                    # This is more complex and might be implemented later
                    pass
                    
        except Exception as e:
            raise Exception(f"Failed to initialize database: {str(e)}")


def check_output_match(expected: str, actual: str) -> Tuple[bool, str]:
    """
    Compare expected output with actual output
    
    Args:
        expected: Expected output string
        actual: Actual output string
        
    Returns:
        Tuple of (is_correct: bool, feedback: str)
    """
    if not expected and not actual:
        return True, "Both outputs are empty - correct!"
    
    # Normalize whitespace for comparison
    expected_clean = expected.strip()
    actual_clean = actual.strip()
    
    if expected_clean == actual_clean:
        return True, "Output matches expected result!"
    
    # Try line-by-line comparison for better feedback
    expected_lines = [line.strip() for line in expected_clean.split('\n')]
    actual_lines = [line.strip() for line in actual_clean.split('\n')]
    
    if len(expected_lines) != len(actual_lines):
        return False, f"Expected {len(expected_lines)} lines, got {len(actual_lines)} lines"
    
    for i, (exp_line, act_line) in enumerate(zip(expected_lines, actual_lines)):
        if exp_line != act_line:
            return False, f"Line {i+1} differs:\nExpected: '{exp_line}'\nActual: '{act_line}'"
    
    return False, "Output doesn't match expected result"