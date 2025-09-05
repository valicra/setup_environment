#!/usr/bin/env python3
"""
Automated Python project setup script with asdf, uv, and pre-commit.
"""

import subprocess
import sys
import os
from pathlib import Path
import json


class ProjectSetup:
    def __init__(self, project_name: str, python_version: str = "3.11.0"):
        self.project_name = project_name
        self.python_version = python_version
        self.project_path = Path.cwd() / project_name
        
    def check_git_status(self, stage: str):
        """Check if Git repository exists."""
        git_dir = self.project_path / ".git"
        print(f"[{stage}] Git repository exists: {git_dir.exists()}")
    
    def run_command(self, command: str, cwd: Path = None, check: bool = True) -> subprocess.CompletedProcess:
        """Run shell command and return result."""
        print(f"Running: {command}")
        try:
            result = subprocess.run(
                command,
                shell=True,
                cwd=cwd or self.project_path,
                capture_output=True,
                text=True,
                check=check
            )
            if result.stdout:
                print(result.stdout)
            return result
        except subprocess.CalledProcessError as e:
            print(f"Error running command: {command}")
            print(f"Error output: {e.stderr}")
            if check:
                raise
            return e
    
    def create_project_directory(self):
        """Create project directory structure."""
        print(f"Creating project directory: {self.project_name}")
        self.project_path.mkdir(exist_ok=True)
        
        # Create basic Python project structure
        (self.project_path / "src").mkdir(exist_ok=True)
        (self.project_path / "tests").mkdir(exist_ok=True)
        (self.project_path / "docs").mkdir(exist_ok=True)
        (self.project_path / "experiments").mkdir(exist_ok=True)

    
    def setup_asdf(self):
        """Set up asdf version management."""
        print("Setting up asdf...")
        
        # Check if asdf is installed
        try:
            subprocess.run(["asdf", "--version"], check=True, capture_output=True)
        except (subprocess.CalledProcessError, FileNotFoundError):
            print("Error: asdf is not installed. Please install asdf first.")
            sys.exit(1)
        
        # Install Python plugin if not already installed
        self.run_command("asdf plugin add python", check=False)
        
        # Install specified Python version
        self.run_command(f"asdf install python {self.python_version}")
        
        # Create .tool-versions file
        tool_versions_content = f"python {self.python_version}\n"
        (self.project_path / ".tool-versions").write_text(tool_versions_content)
        print(f"Created .tool-versions with Python {self.python_version}")
    
    def setup_uv(self):
        """Set up uv package management."""
        print("Setting up uv...")
        
        # Check if uv is installed
        try:
            subprocess.run(["uv", "--version"], check=True, capture_output=True)
        except (subprocess.CalledProcessError, FileNotFoundError):
            print("Error: uv is not installed. Please install uv first.")
            sys.exit(1)
        
        # Initialize uv project
        self.run_command("uv init")
        
        # Add common development dependencies
        dev_deps = [
            "pytest",
            "black",
            "isort",
            "flake8",
            "mypy",
            "pre-commit",
            "pandas",
            "numpy",
            "matplotlib",
            "ipykernel"
        ]
        
        for dep in dev_deps:
            self.run_command(f"uv add --dev {dep}")
        
    
    def setup_precommit(self):
        """Set up pre-commit with basic linting hooks."""
        print("Setting up pre-commit...")
        
        # Create .pre-commit-config.yaml
        precommit_config = {
            "repos": [
                {
                    "repo": "https://github.com/pre-commit/pre-commit-hooks",
                    "rev": "v4.4.0",
                    "hooks": [
                        {"id": "trailing-whitespace"},
                        {"id": "end-of-file-fixer"},
                        {"id": "check-yaml"},
                        {"id": "check-added-large-files"},
                        {"id": "check-merge-conflict"},
                        {"id": "debug-statements"},
                    ]
                },
                {
                    "repo": "https://github.com/psf/black",
                    "rev": "23.3.0",
                    "hooks": [
                        {"id": "black"}
                    ]
                },
                {
                    "repo": "https://github.com/pycqa/isort",
                    "rev": "5.12.0",
                    "hooks": [
                        {"id": "isort", "args": ["--profile", "black"]}
                    ]
                },
                {
                    "repo": "https://github.com/pycqa/flake8",
                    "rev": "6.0.0",
                    "hooks": [
                        {"id": "flake8", "args": ["--max-line-length=88", "--extend-ignore=E203,W503"]}
                    ]
                }
            ]
        }
        
        import yaml
        with open(self.project_path / ".pre-commit-config.yaml", "w") as f:
            yaml.dump(precommit_config, f, default_flow_style=False, sort_keys=False)
        
        # Install pre-commit hooks
        self.run_command("uv run pre-commit install")

        print("Pre-commit hooks installed successfully!")
    
    def create_additional_files(self):
        """Create additional project files."""
        print("Creating additional project files...")
        
        # Create .gitignore
        gitignore_content = """
# Byte-compiled / optimized / DLL files
__pycache__/
*.py[cod]
*$py.class

# C extensions
*.so

# Distribution / packaging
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

# PyInstaller
*.manifest
*.spec

# Installer logs
pip-log.txt
pip-delete-this-directory.txt

# Unit test / coverage reports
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

# Translations
*.mo
*.pot

# Django stuff:
*.log
local_settings.py
db.sqlite3

# Flask stuff:
instance/
.webassets-cache

# Scrapy stuff:
.scrapy

# Sphinx documentation
docs/_build/

# PyBuilder
target/

# Jupyter Notebook
.ipynb_checkpoints

# pyenv
.python-version

# celery beat schedule file
celerybeat-schedule

# SageMath parsed files
*.sage.py

# Environments
.env
.venv
env/
venv/
ENV/
env.bak/
venv.bak/

# Spyder project settings
.spyderproject
.spyproject

# Rope project settings
.ropeproject

# mkdocs documentation
/site

# mypy
.mypy_cache/
.dmypy.json
dmypy.json

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db
""".strip()
        
        (self.project_path / ".gitignore").write_text(gitignore_content)
        
        # Create README.md
        readme_content = f"""# {self.project_name}

## Setup

This project uses:
- **asdf** for Python version management
- **uv** for package management
- **pre-commit** for code quality checks

## Getting Started

1. Ensure you have asdf and uv installed
2. Run `asdf install` to install the correct Python version
3. Run `uv sync` to install dependencies
4. Run `pre-commit install` to set up git hooks

## Development

- Format code: `uv run black .`
- Sort imports: `uv run isort .`
- Run linter: `uv run flake8`
- Run tests: `uv run pytest`
- Type checking: `uv run mypy .`

## Pre-commit Hooks

This project uses pre-commit to ensure code quality. The hooks will run automatically on commit and include:
- Trailing whitespace removal
- End of file fixing
- YAML validation
- Black formatting
- isort import sorting
- flake8 linting
"""
        
        (self.project_path / "README.md").write_text(readme_content)
        
        # Create basic test file
        test_content = f'''"""Tests for {self.project_name}."""

import pytest


def test_example():
    """Example test."""
    assert True
'''
        
        (self.project_path / "tests" / "test_example.py").write_text(test_content)
        
        # Create main module
        main_content = f'''"""Main module for {self.project_name}."""


def main():
    """Main function."""
    print("Hello from {self.project_name}!")


if __name__ == "__main__":
    main()
'''
        
        (self.project_path / "src" / f"{self.project_name.replace('-', '_')}.py").write_text(main_content)

    def setup_project(self):
        """Run complete project setup."""
        print(f"Setting up new Python project: {self.project_name}")
        print(f"Python version: {self.python_version}")
        print("-" * 50)
        
        try:
            self.create_project_directory()
            self.check_git_status("After directory creation")
            
            self.setup_asdf()
            self.check_git_status("After asdf setup")
            
            self.setup_uv()
            self.check_git_status("After uv setup")
            
            self.setup_precommit()
            self.check_git_status("After pre-commit setup")
            
            
            print("-" * 50)
            print(f"✅ Project '{self.project_name}' set up successfully!")
            print(f"📁 Project location: {self.project_path}")
            print("\nNext steps:")
            print(f"1. cd {self.project_name}")
            print("2. Start coding!")
            
        except Exception as e:
            print(f"❌ Error setting up project: {e}")
            sys.exit(1)


def main():
    """Main entry point."""
    if len(sys.argv) < 2:
        print("Usage: python setup_project.py <project_name> [python_version]")
        print("Example: python setup_project.py my-awesome-project 3.11.0")
        sys.exit(1)
    
    project_name = sys.argv[1]
    python_version = sys.argv[2] if len(sys.argv) > 2 else "3.11.0"
    
    setup = ProjectSetup(project_name, python_version)
    setup.setup_project()


if __name__ == "__main__":
    main()