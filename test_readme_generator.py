#!/usr/bin/env python3
"""
Simple tests for readme_generator.py
"""

import tempfile
import os
from pathlib import Path


def test_generate_readme():
    """Test generating a README file."""
    print("Testing README generation...")
    
    # Create a temporary directory with a Python file
    temp_dir = tempfile.mkdtemp()
    test_file = os.path.join(temp_dir, "example.py")
    
    test_code = '''
def hello():
    """Say hello to the world."""
    print("Hello, World!")

class Greeter:
    """A class for greeting people."""
    
    def greet(self, name):
        """Greet someone by name."""
        return f"Hello, {name}!"
'''
    
    with open(test_file, 'w', encoding='utf-8') as f:
        f.write(test_code)
    
    try:
        from readme_generator import generate_readme
        
        readme_content = generate_readme(temp_dir, "Test Project")
        
        # Basic assertions
        assert "# Test Project" in readme_content, "README should contain project title"
        assert "## Installation" in readme_content, "README should contain installation section"
        assert "## Project Structure" in readme_content, "README should contain project structure"
        assert "## Functions" in readme_content, "README should contain functions section"
        assert "## Classes" in readme_content, "README should contain classes section"
        
        print("[OK] README generation test passed")
        
    finally:
        # Cleanup
        os.unlink(test_file)
        os.rmdir(temp_dir)


def test_project_analyzer():
    """Test project analyzer functionality."""
    print("Testing project analyzer...")
    
    # Create a temporary directory with multiple Python files
    temp_dir = tempfile.mkdtemp()
    
    # Create multiple test files
    files = {
        "module1.py": "def func1(): pass",
        "module2.py": "class Class1: pass",
        "subdir/module3.py": "def func2(): pass"
    }
    
    for filepath, content in files.items():
        full_path = os.path.join(temp_dir, filepath)
        os.makedirs(os.path.dirname(full_path), exist_ok=True)
        with open(full_path, 'w', encoding='utf-8') as f:
            f.write(content)
    
    try:
        from readme_generator import ProjectAnalyzer
        
        analyzer = ProjectAnalyzer(temp_dir)
        analyzer.analyze()
        
        # Should find 3 Python files
        assert len(analyzer.files) == 3, f"Expected 3 files, got {len(analyzer.files)}"
        
        # Should find functions and classes
        assert len(analyzer.functions) >= 2, f"Expected at least 2 functions, got {len(analyzer.functions)}"
        assert len(analyzer.classes) >= 1, f"Expected at least 1 class, got {len(analyzer.classes)}"
        
        print("[OK] Project analyzer test passed")
        
    finally:
        # Cleanup
        import shutil
        shutil.rmtree(temp_dir)


if __name__ == "__main__":
    print("Running README generator tests...")
    test_generate_readme()
    test_project_analyzer()
    print("\nAll tests passed!")