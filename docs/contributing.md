# Contributing Guidelines

We welcome contributions to the Drug Side Effects Analysis project! This document provides guidelines for contributing to the project.

## How to Contribute

### Reporting Issues

If you find a bug or have a suggestion for improvement, please:

1. Check if the issue already exists in the [issue tracker](https://github.com/yourusername/drug_side_effects_analysis/issues)
2. If not, create a new issue with:
   - A clear and descriptive title
   - A detailed description of the problem or suggestion
   - Steps to reproduce the issue (if applicable)
   - Expected vs. actual behavior
   - Any relevant screenshots or error messages

### Submitting Pull Requests

1. Fork the repository
2. Create a new branch for your feature or bug fix:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. Make your changes
4. Add or update tests if applicable
5. Update documentation if needed
6. Commit your changes with a clear and descriptive commit message
7. Push your branch to your fork
8. Create a pull request to the main repository

### Code Style

- Follow PEP 8 guidelines for Python code
- Use meaningful variable and function names
- Include docstrings for functions and classes
- Write clear comments for complex logic
- Keep functions focused and modular

### Documentation

- Update README.md if you change functionality
- Add docstrings to new functions and classes
- Update or create documentation files in the `docs/` directory
- Ensure all examples in documentation are working

## Development Setup

1. Fork and clone the repository
2. Create a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Install the package in development mode:
   ```bash
   pip install -e .
   ```

## Testing

- Ensure all existing tests pass before submitting a pull request
- Add new tests for new functionality
- Test your changes with different datasets if applicable

## Code of Conduct

Please be respectful and constructive in all interactions. We are building a community around this project and want to maintain a welcoming environment for all contributors.

## Questions?

If you have any questions about contributing, feel free to:
- Open an issue for discussion
- Contact the maintainers directly

Thank you for your interest in improving this project!