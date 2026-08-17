#!/usr/bin/env python3
"""
README Generator - Generate README.md files for Python projects.
"""

import ast
import os
import click
from pathlib import Path
from typing import Dict, List, Any


class ProjectAnalyzer:
    """Analyzes a Python project directory."""
    
    def __init__(self, project_path: str):
        self.project_path = Path(project_path)
        self.files = []
        self.functions = []
        self.classes = []
        
    def analyze(self):
        """Analyze the project directory."""
        self._find_python_files()
        self._analyze_files()
    
    def _find_python_files(self):
        """Find all Python files in the project."""
        for py_file in self.project_path.rglob("*.py"):
            if not any(part.startswith('.') for part in py_file.parts):
                self.files.append(py_file)
    
    def _analyze_files(self):
        """Analyze each Python file."""
        for filepath in self.files:
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    code = f.read()
                
                tree = ast.parse(code, filename=str(filepath))
                
                # Extract functions
                for node in ast.walk(tree):
                    if isinstance(node, ast.FunctionDef):
                        func_info = {
                            'name': node.name,
                            'file': str(filepath.relative_to(self.project_path)),
                            'lineno': node.lineno,
                            'docstring': ast.get_docstring(node) or "No description"
                        }
                        self.functions.append(func_info)
                    
                    elif isinstance(node, ast.ClassDef):
                        class_info = {
                            'name': node.name,
                            'file': str(filepath.relative_to(self.project_path)),
                            'lineno': node.lineno,
                            'docstring': ast.get_docstring(node) or "No description"
                        }
                        self.classes.append(class_info)
                        
            except Exception as e:
                print(f"Warning: Could not analyze {filepath}: {e}")
    
    def get_project_structure(self) -> str:
        """Get a string representation of the project structure."""
        structure = []
        
        # Add root files
        root_files = [f for f in self.project_path.iterdir() 
                     if f.is_file() and not f.name.startswith('.')]
        
        for file in sorted(root_files):
            structure.append(f"├── {file.name}")
        
        # Add directories (simplified)
        dirs = [d for d in self.project_path.iterdir() 
               if d.is_dir() and not d.name.startswith('.')]
        
        for dir_path in sorted(dirs):
            structure.append(f"├── {dir_path.name}/")
            # Add Python files in directory
            py_files = list(dir_path.glob("*.py"))
            for py_file in sorted(py_files)[:3]:  # Show first 3 files
                structure.append(f"│   ├── {py_file.name}")
            if len(py_files) > 3:
                structure.append(f"│   └── ... ({len(py_files) - 3} more files)")
        
        return "\n".join(structure)


def generate_readme(project_path: str, project_name: str = None) -> str:
    """Generate README content for a Python project."""
    analyzer = ProjectAnalyzer(project_path)
    analyzer.analyze()
    
    if not project_name:
        project_name = Path(project_path).name.replace('-', ' ').replace('_', ' ').title()
    
    # Build README content
    readme_parts = []
    
    # Title
    readme_parts.append(f"# {project_name}\n")
    
    # Description based on files found
    if analyzer.files:
        readme_parts.append(f"A Python project with {len(analyzer.files)} source files.\n")
    else:
        readme_parts.append("A Python project.\n")
    
    # Installation
    readme_parts.append("## Installation\n")
    readme_parts.append("```bash")
    readme_parts.append("pip install -r requirements.txt")
    readme_parts.append("```\n")
    
    # Usage
    readme_parts.append("## Usage\n")
    readme_parts.append("```python")
    readme_parts.append("# Example usage")
    readme_parts.append("import example_module")
    readme_parts.append("example_module.main()")
    readme_parts.append("```\n")
    
    # Project structure
    readme_parts.append("## Project Structure\n")
    readme_parts.append("```")
    readme_parts.append(analyzer.get_project_structure())
    readme_parts.append("```\n")
    
    # Functions documentation
    if analyzer.functions:
        readme_parts.append("## Functions\n")
        for func in analyzer.functions[:10]:  # Show first 10 functions
            readme_parts.append(f"### `{func['name']}`\n")
            readme_parts.append(f"**File:** `{func['file']}` (line {func['lineno']})\n")
            readme_parts.append(f"{func['docstring']}\n")
    
    # Classes documentation
    if analyzer.classes:
        readme_parts.append("## Classes\n")
        for cls in analyzer.classes[:10]:  # Show first 10 classes
            readme_parts.append(f"### `{cls['name']}`\n")
            readme_parts.append(f"**File:** `{cls['file']}` (line {cls['lineno']})\n")
            readme_parts.append(f"{cls['docstring']}\n")
    
    # Requirements
    readme_parts.append("## Requirements\n")
    readme_parts.append("- Python 3.6+\n")
    
    # License
    readme_parts.append("## License\n")
    readme_parts.append("MIT\n")
    
    return "\n".join(readme_parts)


@click.group()
def cli():
    """README Generator - Generate README files for Python projects."""
    pass


@cli.command()
@click.argument('project_path', default='.')
@click.option('--name', '-n', help='Project name for README title')
@click.option('--output', '-o', help='Output file path (default: README.md)')
def generate(project_path, name, output):
    """Generate a README.md file for a Python project."""
    if not os.path.exists(project_path):
        click.echo(f"Error: Path {project_path} does not exist")
        return
    
    readme_content = generate_readme(project_path, name)
    
    if not output:
        output = os.path.join(project_path, "README.md")
    
    with open(output, 'w', encoding='utf-8') as f:
        f.write(readme_content)
    
    click.echo(f"README generated: {output}")
    click.echo(f"Project analyzed: {len(list(Path(project_path).rglob('*.py')))} Python files found")


@cli.command()
def info():
    """Show project information without generating README."""
    project_path = '.'
    analyzer = ProjectAnalyzer(project_path)
    analyzer.analyze()
    
    click.echo(f"Project analysis for: {os.path.abspath(project_path)}")
    click.echo(f"Python files found: {len(analyzer.files)}")
    click.echo(f"Functions found: {len(analyzer.functions)}")
    click.echo(f"Classes found: {len(analyzer.classes)}")
    
    if analyzer.files:
        click.echo("\nFiles:")
        for file in analyzer.files[:10]:
            click.echo(f"  {file.relative_to(project_path)}")
        if len(analyzer.files) > 10:
            click.echo(f"  ... and {len(analyzer.files) - 10} more files")


if __name__ == '__main__':
    cli()