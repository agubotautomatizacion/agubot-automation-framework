# Developer Guide

## Creating Your First Automation

### Basic Automation Template

```python
from agubot import BaseAutomation

class MyFirstAutomation(BaseAutomation):
    """Description of your automation"""
    
    def __init__(self):
        super().__init__("My First Automation")
    
    def execute(self) -> bool:
        """Main automation logic
        
        Returns:
            True if successful, False otherwise
        """
        print("Doing something awesome!")
        return True
```

### Lifecycle Hooks

You can override before/after execution:

```python
class AdvancedAutomation(BaseAutomation):
    def __init__(self):
        super().__init__("Advanced Automation")
        self.setup_done = False
    
    def before_execute(self):
        """Called before execute()"""
        print("Setting up...")
        self.setup_done = True
    
    def execute(self) -> bool:
        """Main logic"""
        print("Running main task...")
        return True
    
    def after_execute(self):
        """Called after execute()"""
        print("Cleaning up...")
        self.setup_done = False
```

## Using the Bot

### Basic Usage

```python
from agubot import Bot
from my_automations import MyAutomation1, MyAutomation2

# Create bot
bot = Bot(name="MyBot")

# Add automations
bot.add_automation(MyAutomation1())
bot.add_automation(MyAutomation2())

# Run all
results = bot.run()
```

### Accessing Results

```python
# Get execution results
results = bot.run()

print(f"Success count: {results['success_count']}")
print(f"Error count: {results['error_count']}")
print(f"Duration: {results['duration_seconds']}s")

# Access individual automation results
for automation_result in results['automations']:
    print(f"{automation_result['name']}: {automation_result['status']}")
```

## Scheduled Automations

Inherit from `ScheduledAutomation` for scheduled tasks:

```python
from agubot import ScheduledAutomation

class DailyTask(ScheduledAutomation):
    def __init__(self):
        super().__init__(
            name="Daily Report",
            schedule_expression="0 9 * * *"  # 9 AM daily
        )
    
    def execute(self) -> bool:
        print("Generating daily report...")
        return True

# Use with APScheduler
from apscheduler.schedulers.background import BackgroundScheduler

scheduler = BackgroundScheduler()
daily_task = DailyTask()

scheduler.add_job(
    daily_task.run,
    trigger="cron",
    hour=9,
    minute=0,
)

scheduler.start()
```

## Webhook Automations

Handle HTTP webhooks:

```python
from agubot import WebhookAutomation

class GitHubAutomation(WebhookAutomation):
    def __init__(self):
        super().__init__(
            name="GitHub Handler",
            endpoint="/webhooks/github"
        )
    
    def execute(self) -> bool:
        print("Processing GitHub event...")
        return True

# Use with Flask
from flask import Flask, request, jsonify

app = Flask(__name__)
github_handler = GitHubAutomation()

@app.route(github_handler.get_endpoint(), methods=['POST'])
def handle_github():
    data = request.json
    result = github_handler.handle_webhook(data)
    return jsonify(result)
```

## Using Utilities

### ConfigManager

```python
from agubot.utils import ConfigManager

# Get optional value
api_key = ConfigManager.get("API_KEY", "default-key")

# Get required value (raises if missing)
required_token = ConfigManager.get_required("AUTH_TOKEN")
```

### APIClient

```python
from agubot.utils import APIClient

client = APIClient(base_url="https://api.example.com")

# GET request
users = client.get("/users")

# POST request
new_user = client.post("/users", data={"name": "John"})

# PUT request
updated = client.put("/users/1", data={"name": "Jane"})

# DELETE request
client.delete("/users/1")
```

### DataProcessor

```python
from agubot.utils import DataProcessor

# Flatten nested dict
nested = {
    "user": {
        "name": "John",
        "contact": {"email": "john@example.com"}
    }
}
flat = DataProcessor.flatten(nested)
# Result: {"user_name": "John", "user_contact_email": "john@example.com"}

# Batch processing
data = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
batches = DataProcessor.batch(data, size=3)
# Result: [[1, 2, 3], [4, 5, 6], [7, 8, 9], [10]]

# Filter dictionary
user = {"id": 1, "name": "John", "password": "secret"}
safe_user = DataProcessor.filter_dict(user, ["id", "name"])
# Result: {"id": 1, "name": "John"}
```

### Logger

```python
from agubot.utils import Logger

Logger.info("Something happened")
Logger.warning("Be careful!")
Logger.error("Something went wrong")
Logger.debug("Debug info")
```

## Error Handling

### Try-Catch Pattern

```python
class RobustAutomation(BaseAutomation):
    def execute(self) -> bool:
        try:
            # Your code here
            result = self.do_something()
            return True
        except ValueError as e:
            print(f"Validation error: {e}")
            return False
        except Exception as e:
            print(f"Unexpected error: {e}")
            return False
    
    def do_something(self):
        raise ValueError("Something went wrong")
```

### Using AutomationResult

```python
from agubot.automations import AutomationResult

class ResultAutomation(BaseAutomation):
    def execute(self) -> AutomationResult:
        try:
            data = {"result": "success"}
            return AutomationResult(
                success=True,
                message="Operation completed",
                data=data
            )
        except Exception as e:
            return AutomationResult(
                success=False,
                message="Operation failed",
                error=str(e)
            )
```

## Best Practices

1. **Keep it Simple** - One responsibility per automation
2. **Add Logging** - Use Logger for debugging
3. **Handle Errors** - Always return bool or raise exceptions gracefully
4. **Document** - Add docstrings to your automations
5. **Test** - Write tests for your automations
6. **Reuse** - Create utilities for common patterns
7. **Secure** - Never hardcode secrets (use environment variables)

## Testing Your Automations

```python
import pytest
from my_automations import MyAutomation

def test_my_automation():
    automation = MyAutomation()
    result = automation.execute()
    assert result is True

def test_automation_with_setup():
    automation = MyAutomation()
    automation.before_execute()
    result = automation.execute()
    automation.after_execute()
    assert result is True
```

## Performance Tips

1. **Use Batch Processing** - Process data in batches
2. **Add Timeouts** - Use timeout parameter in APIClient
3. **Async Tasks** - For heavy I/O, consider async libraries
4. **Caching** - Cache API responses when possible
5. **Monitoring** - Log execution times and metrics

## Resources

- [Full API Reference](API.md)
- [Examples](../examples/)
- [Setup Guide](SETUP.md)
