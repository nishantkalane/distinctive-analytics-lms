#!/usr/bin/env python3
"""
Rebranding script to change remaining Distinctive Analytics references to Distinctive Analytics
"""

import os
import re
from pathlib import Path

def rebrand_file(file_path):
    """Rebrand a single file"""
    try:
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
        
        original_content = content
        
        # Replace all variations of Distinctive Analytics
        replacements = [
            ('Distinctive Analytics', 'Distinctive Analytics'),
            ('Distinctive Analytics', 'Distinctive Analytics'),
            ('Distinctive Analytics', 'Distinctive Analytics'),
            ('distinctiveanalytics.com', 'distinctiveanalytics.com'),
            ('support@distinctiveanalytics.com', 'support@distinctiveanalytics.com'),
            ('admin@distinctiveanalytics.com', 'admin@distinctiveanalytics.com'),
            ('DISTINCTIVE ANALYTICS', 'DISTINCTIVE ANALYTICS'),
        ]
        
        for old, new in replacements:
            content = content.replace(old, new)
        
        # Only write if content changed
        if content != original_content:
            with open(file_path, 'w', encoding='utf-8', errors='ignore') as f:
                f.write(content)
            return True
        return False
    except Exception as e:
        print(f"Error processing {file_path}: {e}")
        return False

def main():
    """Main rebranding function"""
    # Get the project root directory
    project_root = Path(os.path.dirname(os.path.abspath(__file__)))
    
    # File extensions to process
    extensions = ['.py', '.md', '.html', '.js', '.css', '.txt']
    
    # Directories to skip
    skip_dirs = {'.git', '__pycache__', '.venv', 'venv', 'node_modules', 'staticfiles'}
    
    files_updated = 0
    
    print("🎨 Starting rebranding process...")
    print("   Changing 'Distinctive Analytics' to 'Distinctive Analytics'")
    
    # Walk through all files in the project
    for root, dirs, files in os.walk(project_root):
        # Remove skip directories from dirs list
        dirs[:] = [d for d in dirs if d not in skip_dirs]
        
        for file in files:
            if any(file.endswith(ext) for ext in extensions):
                file_path = os.path.join(root, file)
                if rebrand_file(file_path):
                    files_updated += 1
                    print(f"   ✓ Updated: {os.path.relpath(file_path, project_root)}")
    
    print(f"\n🎉 Rebranding complete!")
    print(f"   Files updated: {files_updated}")
    print(f"   Your application is now branded as 'Distinctive Analytics'")

if __name__ == '__main__':
    main()