# Setup Guide

## Requirements

- Python 3.8 or higher
- pip (Python package manager)
- Optional: Virtual environment (recommended)

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/tu-usuario/agubot-automation-framework.git
cd agubot-automation-framework
```

### 2. Create Virtual Environment (Recommended)

```bash
# On Linux/Mac
python3 -m venv venv
source venv/bin/activate

# On Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Verify Installation

```bash
python -c "import agubot; print(f'✅ Agubot {agubot.__version__} installed!')"
```

## Quick Start

### Run Examples

```bash
# Basic example
python examples/example_basic.py

# API integration example
python examples/example_api_sync.py

# Scheduled tasks example
python examples/example_scheduler.py

# Webhook example
python examples/example_webhook.py
```

## Development Setup

### Install in Development Mode

```bash
pip install -e .
```

This allows you to edit the source code and immediately see changes.

### Run Tests

```bash
pytest tests/
```

### Run Tests with Coverage

```bash
pytest --cov=src tests/
```

## Directory Structure

```
agubot-automation-framework/
├── src/
│   └── agubot/              # Main package
│       ├── __init__.py
│       ├── core.py          # Core Bot engine
│       ├── automations.py   # Base automation classes
│       └── utils.py         # Utilities
├── examples/                # Example automations
├── tests/                   # Test suite
├── docs/                    # Documentation
├── requirements.txt         # Dependencies
├── setup.py                 # Package configuration
├── LICENSE
└── README.md
```

## Configuration

### Using Environment Variables

Create a `.env` file in your project root:

```env
BOT_NAME=MyAwesomeBot
API_KEY=your-api-key-here
DEBUG=true
```

Then use in your code:

```python
from agubot.utils import ConfigManager

bot_name = ConfigManager.get("BOT_NAME", "DefaultBot")
api_key = ConfigManager.get_required("API_KEY")
```

## Next Steps

- Read [GUIDE.md](GUIDE.md) to create your first automation
- Check examples in `examples/` folder
- Explore the API in the [API Reference](API.md)

## Troubleshooting

### Import Errors

If you get `ModuleNotFoundError: No module named 'agubot'`:

```bash
# Install in development mode
pip install -e .
```

### Missing Dependencies

```bash
# Reinstall dependencies
pip install --upgrade -r requirements.txt
```

### Tests Failing

```bash
# Make sure pytest is installed
pip install pytest pytest-cov

# Run tests with verbose output
pytest -v tests/
```

## Getting Help

- Check [GitHub Issues](https://github.com/tu-usuario/agubot-automation-framework/issues)
- Read the documentation in `docs/`
- Check examples in `examples/`
