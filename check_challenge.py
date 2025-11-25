#!/usr/bin/env python3
"""
Simple test to check challenge details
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

from coding_quiz.models import CodingChallenge

def check_challenge():
    challenge = CodingChallenge.objects.filter(title='Print Hello World').first()
    if challenge:
        print(f'Challenge: {challenge.title}')
        print(f'Test cases: {challenge.test_cases}')
        print(f'Type: {type(challenge.test_cases)}')
        
        if isinstance(challenge.test_cases, list):
            for i, tc in enumerate(challenge.test_cases):
                print(f'Test {i+1}: {tc}')
                expected = tc.get('expected_output', '')
                print(f'  Expected output: {repr(expected)}')
        else:
            print(f'Old format: {challenge.test_cases}')
    else:
        print('Challenge not found')

if __name__ == "__main__":
    check_challenge()