# README Generator

A simple tool to generate README.md files for Python projects based on code analysis.

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
# Generate README for current directory
python readme_generator.py generate

# Generate README for a specific directory
python readme_generator.py generate path/to/project

# Generate with custom project name
python readme_generator.py generate --name "My Project" path/to/project
```

## Features

- Automatically detects Python files
- Extracts function and class docstrings
- Identifies project structure
- Generates basic README with:
  - Project description
  - Installation instructions
  - Usage examples
  - File structure
  - Function/class documentation

## Requirements

- Python 3.6+

## License

MIT