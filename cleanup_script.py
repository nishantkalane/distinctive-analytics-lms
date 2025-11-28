#!/usr/bin/env python3
"""
Distinctive Analytics Cleanup Script
Removes development and temporary files that are not needed in production
"""

import os
import shutil
from pathlib import Path

def cleanup_development_files():
    """Clean up development and analysis files"""
    print("Starting Distinctive Analytics cleanup...")
    
    # Analysis scripts (safe to remove after development)
    analysis_files = [
        "analyze_file_structure.py",
        "check_sql_setup.py", 
        "cleanup_quiz_attempts.py",
        "cleanup_analysis.py",
        "comprehensive_lms_analysis.py",
        "db_capacity_check.py",
        "optimize_performance.py",
        "optimize_performance_enhanced.py", 
        "setup_sql_database.py",
        "sql_validator.py"
    ]
    
    # Development files
    development_files = [
        "create_demo_quiz.py"
    ]
    
    # Test files (keep if you plan to run tests, otherwise remove)
    test_files = [
        "lms_load_test.py",
        "quick_capacity_test.py", 
        "test_compatibility.py",
        "test_database_setup.py",
        "test_enhancements.py",
        "test_executor.py",
        "test_final_comprehensive.py",
        "test_new_quizzes.py", 
        "test_sql_execution.py",
        "test_submission_flow.py",
        "test_web_interface.py"
    ]
    
    # Documentation drafts (can be archived)
    doc_drafts = [
        "IMPLEMENTATION_COMPLETE.md",
        "SQL_DATABASE_SETUP_GUIDE.md", 
        "SECURITY_CHECKLIST.md",
        "TODO.md"
    ]
    
    # Backup files
    backup_files = [
        "static/img/archive/brand.svg.bak",
        "static/img/archive/favicon.png.bak"
    ]
    
    removed_count = 0
    
    print("\n=== Removing Analysis Scripts ===")
    for file_path in analysis_files:
        if Path(file_path).exists():
            try:
                os.remove(file_path)
                print(f"Removed: {file_path}")
                removed_count += 1
            except Exception as e:
                print(f"Failed to remove {file_path}: {e}")
    
    print("\n=== Removing Development Files ===")
    for file_path in development_files:
        if Path(file_path).exists():
            try:
                os.remove(file_path)
                print(f"Removed: {file_path}")
                removed_count += 1
            except Exception as e:
                print(f"Failed to remove {file_path}: {e}")
    
    print("\n=== Removing Backup Files ===")
    for file_path in backup_files:
        if Path(file_path).exists():
            try:
                os.remove(file_path)
                print(f"Removed: {file_path}")
                removed_count += 1
            except Exception as e:
                print(f"Failed to remove {file_path}: {e}")
    
    print(f"\n=== Test Files (Review Before Removing) ===")
    print("The following test files were found:")
    for file_path in test_files:
        if Path(file_path).exists():
            print(f"  - {file_path}")
    
    print(f"\n=== Documentation Drafts (Review Before Removing) ===") 
    print("The following documentation drafts were found:")
    for file_path in doc_drafts:
        if Path(file_path).exists():
            print(f"  - {file_path}")
    
    print(f"\nCleanup complete! Removed {removed_count} files.")
    print("\nNote: Test files and documentation drafts were left for your review.")
    print("Remove them manually if not needed.")

if __name__ == "__main__":
    cleanup_development_files()
