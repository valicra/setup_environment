# Python Project Setup Automation

A comprehensive automation tool for setting up modern Python projects with industry best practices. This repository provides both Python and shell script versions to bootstrap Python projects with asdf version management, uv package management, and pre-commit hooks.

## 🚀 Quick Start

### Python Version
```bash
# Clone the repository
git clone https://github.com/yourusername/python-project-setup.git
cd python-project-setup

# Run the setup script
python setup_project.py my-awesome-project 3.11.0
```

### Shell Version
```bash
# Make the script executable
chmod +x quick_setup.sh

# Run the setup
./quick_setup.sh my-awesome-project 3.11.0
```

## 📦 What Gets Created

The automation creates a complete Python project structure with:

### Project Structure
```
my-awesome-project/
├── .git/                          # Git repository (initialized automatically)
├── .tool-versions                 # asdf version specification
├── pyproject.toml                 # uv/Python project configuration  
├── .pre-commit-config.yaml        # Pre-commit hooks configuration
├── .gitignore                     # Comprehensive Python .gitignore
├── README.md                      # Project documentation
├── src/
│   └── my_awesome_project.py      # Main module
├── tests/
│   └── test_example.py            # Example test
├── docs/                          # Documentation directory
└── experiments/                   # Experimentation directory (Python version only)
```

### Development Dependencies
The following development tools are automatically installed:
- **pytest** - Testing framework
- **black** - Code formatter
- **isort** - Import sorter
- **flake8** - Linting
- **mypy** - Type checking
- **pre-commit** - Git hooks manager
- **pandas** - Data manipulation
- **numpy** - Numerical computing
- **matplotlib** - Plotting
- **ipykernel** - Jupyter kernel support

### Pre-commit Hooks
Automatically configured hooks that run on every commit:
- Trailing whitespace removal
- End-of-file fixing
- YAML validation
- Large file detection
- Merge conflict detection
- Debug statement detection
- Black code formatting
- isort import sorting
- flake8 linting

## 🛠 Prerequisites

Before using these scripts, ensure you have the following tools installed:

### Required Tools
- **[asdf](https://asdf-vm.com/)** - Version manager
  ```bash
  # macOS with Homebrew
  brew install asdf
  
  # Ubuntu/Debian
  git clone https://github.com/asdf-vm/asdf.git ~/.asdf --branch v0.13.1
  ```

- **[uv](https://docs.astral.sh/uv/)** - Python package manager
  ```bash
  # Install via pip
  pip install uv
  
  # Or via Homebrew (macOS)
  brew install uv
  
  # Or via curl
  curl -LsSf https://astral.sh/uv/install.sh | sh
  ```

### Optional Tools
- **Git** (usually pre-installed on most systems)
- **Python** (will be installed by asdf)

## 📋 Usage

### Python Script (`setup_project.py`)

```bash
python setup_project.py <project_name> [python_version]
```

**Parameters:**
- `project_name` (required): Name of your project
- `python_version` (optional): Python version to use (default: 3.11.0)

**Examples:**
```bash
# Basic usage with default Python version (3.11.0)
python setup_project.py data-analysis-tool

# Specify Python version
python setup_project.py web-scraper 3.12.0

# Machine learning project
python setup_project.py ml-classifier 3.10.0
```

### Shell Script (`quick_setup.sh`)

```bash
./quick_setup.sh <project_name> [python_version]
```

**Parameters:**
- `project_name` (required): Name of your project  
- `python_version` (optional): Python version to use (default: 3.11.0)

**Examples:**
```bash
# Basic usage
./quick_setup.sh api-client

# With specific Python version
./quick_setup.sh discord-bot 3.11.0
```

## 🔄 Post-Setup Workflow

After running the setup script:

1. **Navigate to your project:**
   ```bash
   cd your-project-name
   ```

2. **Verify the setup:**
   ```bash
   # Check Python version
   python --version
   
   # Check installed packages
   uv pip list
   
   # Run tests
   uv run pytest
   ```

3. **Start developing:**
   ```bash
   # Edit your main module
   code src/your_project_name.py
   
   # Run your code
   uv run python src/your_project_name.py
   
   # Start Jupyter Lab for data work
   uv run jupyter lab
   ```

4. **Code quality commands:**
   ```bash
   # Format code
   uv run black .
   
   # Sort imports  
   uv run isort .
   
   # Run linter
   uv run flake8
   
   # Type checking
   uv run mypy .
   ```

## 🎯 Key Features

### Version Management with asdf
- **Consistent environments** across team members
- **Easy Python version switching** per project
- **Automatic version installation** if not present

### Modern Package Management with uv
- **Fast dependency resolution** and installation
- **Lock file generation** for reproducible builds
- **Virtual environment management**
- **Compatible with pip** ecosystem

### Code Quality Enforcement
- **Automated formatting** with Black
- **Import organization** with isort
- **Linting** with flake8
- **Type checking** with mypy
- **Pre-commit hooks** prevent bad commits

### Development Ready
- **Testing framework** pre-configured
- **Jupyter support** for data science work
- **Common data science libraries** included
- **Git repository** initialized with sensible defaults

## 🔧 Customization

### Modifying Dependencies
Edit the dependency lists in either script:

**Python version (`setup_project.py`):**
```python
dev_deps = [
    "pytest",
    "black", 
    "isort",
    # Add your preferred packages here
    "requests",
    "click",
]
```

**Shell version (`quick_setup.sh`):**
```bash
uv add --dev pytest black isort your-package-here
```

### Customizing Pre-commit Hooks
Modify the `.pre-commit-config.yaml` section in either script to add or remove hooks according to your preferences.

### Project Structure
The Python version creates an additional `experiments/` directory for data science workflows. You can modify the `create_project_directory()` method to customize the folder structure.

## 🆚 Python vs Shell Version

| Feature | Python Script | Shell Script |
|---------|---------------|--------------|
| **Portability** | Cross-platform | Unix/Linux/macOS only |
| **Error Handling** | Comprehensive | Basic |
| **Extensibility** | Highly modular | Simple and fast |
| **Project Structure** | More directories | Minimal structure |
| **Execution Speed** | Slower startup | Very fast |
| **Dependencies** | Requires Python | Just bash |

**Choose Python script if:**
- You need cross-platform compatibility
- You want to extend/modify functionality
- You prefer comprehensive error handling

**Choose shell script if:**
- You're on Unix/Linux/macOS
- You want maximum speed
- You prefer simplicity

## 🚨 Troubleshooting

### Common Issues

**asdf not found:**
```bash
# Make sure asdf is in your PATH
echo 'export PATH="$HOME/.asdf/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

**uv not found:**
```bash
# Install uv
pip install uv
# or
curl -LsSf https://astral.sh/uv/install.sh | sh
```

**Python version not available:**
```bash
# List available Python versions
asdf list all python

# Install specific version
asdf install python 3.11.0
```

**Pre-commit hooks failing:**
```bash
# Update hook repositories
uv run pre-commit autoupdate

# Run hooks manually
uv run pre-commit run --all-files
```

### Debug Mode
For the Python script, you can add debugging by modifying the `run_command` method to show more verbose output.



## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **[asdf](https://asdf-vm.com/)** - Universal version manager
- **[uv](https://docs.astral.sh/uv/)** - Fast Python package manager
- **[pre-commit](https://pre-commit.com/)** - Git hooks framework
- **Python community** - For excellent tooling ecosystem

## 📊 Project Stats

![Python](https://img.shields.io/badge/python-3.10%2B-blue.svg)
![Shell](https://img.shields.io/badge/shell-bash-green.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)
![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)

---

**Happy coding!** 🐍✨