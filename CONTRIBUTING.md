# Agubot - Contributing Guide

We love your input! We want to make contributing to Agubot as easy and transparent as possible.

## Getting Started

1. Fork the repository
2. Clone your fork locally
3. Create a new branch for your feature: `git checkout -b feature/AmazingFeature`
4. Make your changes
5. Test your changes: `pytest tests/`
6. Commit your changes: `git commit -m 'Add AmazingFeature'`
7. Push to your fork: `git push origin feature/AmazingFeature`
8. Open a Pull Request

## Development Setup

```bash
# Clone the repo
git clone https://github.com/your-username/agubot-automation-framework.git
cd agubot-automation-framework

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install development dependencies
pip install -r requirements.txt
pip install pytest pytest-cov black pylint mypy

# Install in development mode
pip install -e .
```

## Code Style

We use:
- **black** for code formatting
- **pylint** for linting
- **mypy** for type checking

```bash
# Format code
black src/ examples/ tests/

# Check style
pylint src/

# Type checking
mypy src/
```

## Testing

```bash
# Run tests
pytest tests/

# Run with coverage
pytest --cov=src tests/

# Run specific test file
pytest tests/test_core.py -v
```

## Pull Request Process

1. Update the README.md with any new features
2. Update the CHANGELOG.md with your changes
3. Ensure all tests pass: `pytest tests/`
4. Ensure code is formatted: `black .`
5. Ensure no linting errors: `pylint src/`
6. Update documentation if needed

## Reporting Bugs

Report bugs using GitHub Issues. Include:
- Clear description
- Steps to reproduce
- Expected behavior
- Actual behavior
- Python version
- Operating system

## Suggesting Enhancements

Use GitHub Discussions for feature suggestions. Include:
- Clear use case
- How it would help
- Possible implementation approach

## Code of Conduct

- Be respectful and inclusive
- Assume good intent
- Focus on the code, not the person
- Help others learn

## License

By contributing, you agree that your contributions will be licensed under its MIT License.

## Questions?

Feel free to open an issue or reach out on GitHub Discussions!

---

Thank you for contributing to Agubot! 🎉
