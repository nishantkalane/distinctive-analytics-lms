#!/usr/bin/env python3
"""
Fix the electronics products challenge expectation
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

def fix_electronics_challenge():
    challenge = CodingChallenge.objects.filter(title='Find Products by Category').first()
    if challenge:
        print(f'Current expectation: {challenge.test_cases[0]["expected_output"]}')
        
        # Update the expected output
        challenge.test_cases[0]['expected_output'] = '8 rows returned'
        challenge.save()
        
        print('✅ Fixed to: 8 rows returned')
    else:
        print('❌ Challenge not found')

if __name__ == "__main__":
    fix_electronics_challenge()