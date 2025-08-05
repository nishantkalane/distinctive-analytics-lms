from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from coding_quiz.models import CodingQuiz, CodingChallenge

User = get_user_model()


class Command(BaseCommand):
    help = 'Create sample coding quizzes for testing'

    def handle(self, *args, **options):
        # Get or create a superuser to assign as quiz creator
        try:
            creator = User.objects.filter(is_superuser=True).first()
            if not creator:
                self.stdout.write(self.style.ERROR('No superuser found. Please create a superuser first.'))
                return
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error finding superuser: {e}'))
            return

        # Create Python Quiz
        python_quiz, created = CodingQuiz.objects.get_or_create(
            title="Python Fundamentals Quiz",
            defaults={
                'description': 'Test your Python programming skills with basic to intermediate challenges covering loops, conditionals, functions, and data structures.',
                'subject': 'python',
                'difficulty': 'easy',
                'time_limit': 45,
                'created_by': creator,
                'is_active': True,
            }
        )

        if created:
            self.stdout.write(self.style.SUCCESS(f'Created quiz: {python_quiz.title}'))
            
            # Add challenges to Python quiz
            challenges_data = [
                {
                    'question_number': 1,
                    'title': 'Hello World',
                    'question_text': 'Write a Python program that prints "Hello, World!" to the console.',
                    'starter_code': '# Write your code here\n',
                    'expected_output': 'Hello, World!',
                    'test_input': '',
                    'points': 5,
                },
                {
                    'question_number': 2,
                    'title': 'Sum of Two Numbers',
                    'question_text': 'Write a program that takes two numbers as input and prints their sum.\nThe input will be given on separate lines.',
                    'starter_code': '# Read two numbers and print their sum\n',
                    'expected_output': '15',
                    'test_input': '5\n10',
                    'points': 10,
                },
                {
                    'question_number': 3,
                    'title': 'Even or Odd',
                    'question_text': 'Write a program that checks if a given number is even or odd.\nPrint "Even" if the number is even, "Odd" if it\'s odd.',
                    'starter_code': '# Check if number is even or odd\nn = int(input())\n',
                    'expected_output': 'Even',
                    'test_input': '4',
                    'points': 10,
                },
                {
                    'question_number': 4,
                    'title': 'Factorial Calculation',
                    'question_text': 'Write a function to calculate the factorial of a given number.\nThe input number will be provided via input().',
                    'starter_code': 'def factorial(n):\n    # Write your code here\n    pass\n\nn = int(input())\nprint(factorial(n))',
                    'expected_output': '120',
                    'test_input': '5',
                    'points': 15,
                },
                {
                    'question_number': 5,
                    'title': 'List Maximum',
                    'question_text': 'Given a list of numbers, find and print the maximum number.\nThe first line contains the count of numbers, followed by the numbers themselves.',
                    'starter_code': '# Find maximum in a list\nn = int(input())\nnumbers = []\nfor i in range(n):\n    numbers.append(int(input()))\n\n# Your code here\n',
                    'expected_output': '25',
                    'test_input': '4\n10\n25\n5\n15',
                    'points': 15,
                },
                {
                    'question_number': 6,
                    'title': 'String Reversal',
                    'question_text': 'Write a program that takes a string as input and prints it in reverse.',
                    'starter_code': '# Reverse a string\ns = input()\n',
                    'expected_output': 'nohtyP',
                    'test_input': 'Python',
                    'points': 10,
                },
                {
                    'question_number': 7,
                    'title': 'Count Vowels',
                    'question_text': 'Write a program that counts the number of vowels (a, e, i, o, u) in a given string (case insensitive).',
                    'starter_code': '# Count vowels in a string\ns = input()\n',
                    'expected_output': '1',
                    'test_input': 'Python',
                    'points': 15,
                },
                {
                    'question_number': 8,
                    'title': 'Prime Number Check',
                    'question_text': 'Write a program to check if a given number is prime.\nPrint "Prime" if it is prime, "Not Prime" otherwise.',
                    'starter_code': '# Check if number is prime\nn = int(input())\n',
                    'expected_output': 'Prime',
                    'test_input': '17',
                    'points': 20,
                },
                {
                    'question_number': 9,
                    'title': 'Fibonacci Sequence',
                    'question_text': 'Generate the first n numbers of the Fibonacci sequence.\nPrint each number on a separate line.',
                    'starter_code': '# Generate Fibonacci sequence\nn = int(input())\n',
                    'expected_output': '0\n1\n1\n2\n3',
                    'test_input': '5',
                    'points': 25,
                },
                {
                    'question_number': 10,
                    'title': 'Dictionary Operations',
                    'question_text': 'Given a list of words, create a dictionary that counts the frequency of each word.\nPrint the word with the highest frequency.',
                    'starter_code': '# Count word frequencies\nn = int(input())\nwords = []\nfor i in range(n):\n    words.append(input())\n\n# Your code here\n',
                    'expected_output': 'python',
                    'test_input': '5\npython\njava\npython\nc++\npython',
                    'points': 25,
                },
            ]

            for challenge_data in challenges_data:
                CodingChallenge.objects.create(
                    quiz=python_quiz,
                    **challenge_data
                )

        # Create SQL Quiz
        sql_quiz, created = CodingQuiz.objects.get_or_create(
            title="SQL Basics Quiz",
            defaults={
                'description': 'Test your SQL knowledge with basic SELECT, WHERE, JOIN, and aggregate function queries.',
                'subject': 'sql',
                'difficulty': 'easy',
                'time_limit': 30,
                'created_by': creator,
                'is_active': True,
            }
        )

        if created:
            self.stdout.write(self.style.SUCCESS(f'Created quiz: {sql_quiz.title}'))
            
            # Add challenges to SQL quiz
            sql_challenges = [
                {
                    'question_number': 1,
                    'title': 'Select All Records',
                    'question_text': 'Write a SQL query to select all records from the "students" table.',
                    'starter_code': '-- Write your SQL query here\n',
                    'expected_output': 'SELECT * FROM students;',
                    'test_input': '',
                    'points': 5,
                },
                {
                    'question_number': 2,
                    'title': 'Filter by Condition',
                    'question_text': 'Write a SQL query to select all students where age is greater than 18.',
                    'starter_code': '-- Write your SQL query here\n',
                    'expected_output': 'SELECT * FROM students WHERE age > 18;',
                    'test_input': '',
                    'points': 10,
                },
                # Add more SQL challenges as needed...
            ]

            for challenge_data in sql_challenges:
                CodingChallenge.objects.create(
                    quiz=sql_quiz,
                    **challenge_data
                )

        # Create JavaScript Quiz
        js_quiz, created = CodingQuiz.objects.get_or_create(
            title="JavaScript Fundamentals",
            defaults={
                'description': 'Practice JavaScript basics including variables, functions, arrays, and objects.',
                'subject': 'javascript',
                'difficulty': 'medium',
                'time_limit': 40,
                'created_by': creator,
                'is_active': True,
            }
        )

        if created:
            self.stdout.write(self.style.SUCCESS(f'Created quiz: {js_quiz.title}'))

        self.stdout.write(self.style.SUCCESS('Sample coding quizzes created successfully!'))
