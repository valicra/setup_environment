#!/bin/bash

# Quick Python project setup with asdf, uv, and pre-commit
# Usage: ./quick_setup.sh <project_name> [python_version]

set -e

PROJECT_NAME=$1
PYTHON_VERSION=${2:-"3.11.0"}

if [ -z "$PROJECT_NAME" ]; then
    echo "Usage: $0 <project_name> [python_version]"
    echo "Example: $0 my-project 3.11.0"
    exit 1
fi

echo "🚀 Setting up Python project: $PROJECT_NAME"
echo "🐍 Python version: $PYTHON_VERSION"
echo "----------------------------------------"

# Create project directory
echo "📁 Creating project directory..."
mkdir -p "$PROJECT_NAME"
cd "$PROJECT_NAME"

# Create basic structure
mkdir -p src tests docs

# Setup asdf
echo "🔧 Setting up asdf..."
echo "python $PYTHON_VERSION" > .tool-versions
asdf plugin add python 2>/dev/null || true
asdf install python $PYTHON_VERSION
asdf reshim python

# Setup uv
echo "📦 Setting up uv..."
uv init --no-readme

# Add development dependencies
echo "📚 Adding development dependencies..."
uv add --dev pytest black isort flake8 mypy pre-commit pyyaml pandas numpy matplotlib ipykernel

# Create .pre-commit-config.yaml
echo "🪝 Setting up pre-commit..."
cat > .pre-commit-config.yaml << 'EOF'
repos:
  - repo: https://github.com/pre-commit/pre-commit-hooks
    rev: v4.4.0
    hooks:
      - id: trailing-whitespace
      - id: end-of-file-fixer
      - id: check-yaml
      - id: check-added-large-files
      - id: check-merge-conflict
      - id: debug-statements

  - repo: https://github.com/psf/black
    rev: 23.3.0
    hooks:
      - id: black

  - repo: https://github.com/pycqa/isort
    rev: 5.12.0
    hooks:
      - id: isort
        args: [--profile, black]

  - repo: https://github.com/pycqa/flake8
    rev: 6.0.0
    hooks:
      - id: flake8
        args: [--max-line-length=88, --extend-ignore=E203,W503]
EOF

# Install pre-commit hooks
uv run pre-commit install

# Create .gitignore
echo "📝 Creating .gitignore..."
cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Testing
htmlcov/
.tox/
.coverage
.coverage.*
.cache
nosetests.xml
coverage.xml
*.cover
.hypothesis/
.pytest_cache/

# Environment
.env
.venv
env/
venv/
ENV/
env.bak/
venv.bak/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
EOF

# Create basic files
echo "📄 Creating project files..."

# Main module
SAFE_NAME=$(echo "$PROJECT_NAME" | tr '-' '_')
cat > "src/$SAFE_NAME.py" << EOF
"""Main module for $PROJECT_NAME."""


def main():
    """Main function."""
    print("Hello from $PROJECT_NAME!")


if __name__ == "__main__":
    main()
EOF

# Test file
cat > tests/test_example.py << EOF
"""Tests for $PROJECT_NAME."""

import pytest


def test_example():
    """Example test."""
    assert True
EOF

# README
cat > README.md << EOF
# $PROJECT_NAME

## Setup

This project uses:
- **asdf** for Python version management (Python $PYTHON_VERSION)
- **uv** for package management
- **pre-commit** for code quality checks

## Getting Started

1. Ensure you have asdf and uv installed
2. Run \`asdf install\` to install the correct Python version
3. Run \`uv sync\` to install dependencies

## Development

- Format code: \`uv run black .\`
- Sort imports: \`uv run isort .\`
- Run linter: \`uv run flake8\`
- Run tests: \`uv run pytest\`
- Type checking: \`uv run mypy .\`

## Pre-commit Hooks

Pre-commit hooks are installed and will run automatically on commit.
EOF

# Initialize git
echo "🔄 Initializing git repository..."
git init
git add .
git commit -m "Initial commit: Python project setup with asdf, uv, and pre-commit"

echo "----------------------------------------"
echo "✅ Project '$PROJECT_NAME' set up successfully!"
echo "📁 Project location: $(pwd)"
echo ""
echo "Next steps:"
echo "  1. cd $PROJECT_NAME  # (if not already there)"
echo "  2. Start coding!"
echo ""
echo "Quick commands:"
echo "  uv run python src/$SAFE_NAME.py    # Run main module"
echo "  uv run pytest                       # Run tests"
echo "  uv run jupyter lab                  # Start Jupyter Lab"
echo "  uv run black .                      # Format code"