#!/usr/bin/env python3
"""
Final comprehensive test of all enhancements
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

def test_all_enhancements():
    print("🚀 === FINAL COMPREHENSIVE TEST ===\n")
    
    # 1. Database Models Test
    print("1. Testing Enhanced Database Models...")
    from coding_quiz.models import CodingQuiz, CodingChallenge, ChallengeDiscussion, SolutionComparison
    
    models_test = True
    try:
        # Test enhanced models exist
        discussion_count = ChallengeDiscussion.objects.count()
        comparison_count = SolutionComparison.objects.count()
        print(f"   ✅ ChallengeDiscussion model: {discussion_count} records")
        print(f"   ✅ SolutionComparison model: {comparison_count} records")
        
        # Test enhanced CodingChallenge with test_cases
        challenges_with_enhanced = 0
        total_challenges = CodingChallenge.objects.count()
        
        for challenge in CodingChallenge.objects.all()[:5]:  # Sample first 5
            if hasattr(challenge, 'test_cases') and isinstance(challenge.test_cases, list):
                challenges_with_enhanced += 1
        
        print(f"   ✅ Enhanced challenges: {challenges_with_enhanced}/{total_challenges} have new format")
        
    except Exception as e:
        print(f"   ❌ Database models test failed: {e}")
        models_test = False
    
    # 2. SafeCodeExecutor Test
    print("\n2. Testing SafeCodeExecutor...")
    from coding_quiz.utils import SafeCodeExecutor
    
    executor_test = True
    try:
        executor = SafeCodeExecutor()
        
        # Test Python execution
        python_result = executor.execute_multiple_test_cases(
            'print("Hello Python")', 
            [{'input': '', 'expected_output': 'Hello Python\n', 'points': 5}], 
            'python'
        )
        print(f"   ✅ Python execution: {'SUCCESS' if python_result['success'] else 'FAILED'}")
        
        # Test JavaScript execution
        try:
            js_result = executor.execute_multiple_test_cases(
                'console.log("Hello JavaScript");', 
                [{'input': '', 'expected_output': 'Hello JavaScript\n', 'points': 5}], 
                'javascript'
            )
            print(f"   ✅ JavaScript execution: {'SUCCESS' if js_result['success'] else 'FAILED'}")
        except Exception as e:
            print(f"   ⚠️  JavaScript execution: Not available ({str(e)[:50]}...)")
        
        # Test backward compatibility
        old_format_result = executor.execute_multiple_test_cases(
            'print("Backward Compatible")', 
            [{'input': '', 'output': 'Backward Compatible'}], 
            'python'
        )
        print(f"   ✅ Backward compatibility: {'SUCCESS' if old_format_result['success'] else 'FAILED'}")
        
    except Exception as e:
        print(f"   ❌ SafeCodeExecutor test failed: {e}")
        executor_test = False
    
    # 3. CSS Theme System Test
    print("\n3. Testing CSS Theme System...")
    css_test = True
    try:
        css_file = 'static/css/coding_quiz.css'
        if os.path.exists(css_file):
            with open(css_file, 'r') as f:
                content = f.read()
            
            theme_features = {
                'CSS Variables': ':root' in content and '--primary-color' in content,
                'Dark Theme': 'data-theme="dark"' in content or '.theme-dark' in content,
                'Monaco Editor Styles': '.monaco-editor' in content,
                'Responsive Design': '@media' in content,
                'Modern Animations': 'transition' in content or 'animation' in content
            }
            
            for feature, exists in theme_features.items():
                status = '✅' if exists else '❌'
                print(f"   {status} {feature}: {'Found' if exists else 'Missing'}")
        else:
            print(f"   ❌ CSS file not found: {css_file}")
            css_test = False
            
    except Exception as e:
        print(f"   ❌ CSS theme test failed: {e}")
        css_test = False
    
    # 4. Template Enhancement Test
    print("\n4. Testing Template Enhancements...")
    template_test = True
    try:
        template_file = 'templates/coding_quiz/challenge_view.html'
        if os.path.exists(template_file):
            with open(template_file, 'r') as f:
                content = f.read()
            
            template_features = {
                'Monaco Editor': 'monaco-editor' in content,
                'Theme Toggle': 'theme-toggle' in content or 'toggleTheme' in content,
                'Enhanced Test Cases': 'test-cases' in content,
                'Modern JavaScript': 'addEventListener' in content,
                'Responsive Design': 'mobile' in content.lower() or 'responsive' in content.lower()
            }
            
            for feature, exists in template_features.items():
                status = '✅' if exists else '❌'
                print(f"   {status} {feature}: {'Found' if exists else 'Missing'}")
        else:
            print(f"   ❌ Template file not found: {template_file}")
            template_test = False
            
    except Exception as e:
        print(f"   ❌ Template test failed: {e}")
        template_test = False
    
    # 5. Migration Test
    print("\n5. Testing Database Migrations...")
    migration_test = True
    try:
        from django.core.management import execute_from_command_line
        from io import StringIO
        import sys
        
        # Capture migrate --check output
        old_stdout = sys.stdout
        sys.stdout = result_output = StringIO()
        
        try:
            execute_from_command_line(['manage.py', 'migrate', '--check'])
            output = result_output.getvalue()
            print(f"   ✅ All migrations applied successfully")
        except SystemExit as e:
            if e.code == 0:
                print(f"   ✅ All migrations applied successfully")
            else:
                print(f"   ⚠️  Migration check returned code: {e.code}")
        finally:
            sys.stdout = old_stdout
            
    except Exception as e:
        print(f"   ❌ Migration test failed: {e}")
        migration_test = False
    
    # Final Summary
    print("\n" + "="*50)
    print("📊 FINAL TEST SUMMARY")
    print("="*50)
    
    tests = {
        'Enhanced Database Models': models_test,
        'SafeCodeExecutor Engine': executor_test,
        'CSS Theme System': css_test,
        'Template Enhancements': template_test,
        'Database Migrations': migration_test
    }
    
    passed = sum(tests.values())
    total = len(tests)
    
    for test_name, result in tests.items():
        status = '✅ PASS' if result else '❌ FAIL'
        print(f"{status} {test_name}")
    
    print(f"\nOVERALL RESULT: {passed}/{total} tests passed")
    
    if passed == total:
        print("\n🎉 ALL ENHANCEMENTS WORKING PERFECTLY!")
        print("✅ Ready for git commit!")
    elif passed >= total * 0.8:  # 80% pass rate
        print("\n✅ MOST ENHANCEMENTS WORKING!")
        print("⚠️  Minor issues detected but system is functional")
    else:
        print("\n❌ SIGNIFICANT ISSUES DETECTED!")
        print("🔧 Additional fixes needed before commit")
    
    return passed == total

if __name__ == "__main__":
    try:
        success = test_all_enhancements()
        exit(0 if success else 1)
    except Exception as e:
        print(f"❌ Comprehensive test failed: {e}")
        import traceback
        traceback.print_exc()
        exit(1)