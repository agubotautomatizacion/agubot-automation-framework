"""
Example 1: Basic automation
Getting started with Agubot
"""

import sys
from pathlib import Path

# Add src to path for development
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from agubot import Bot, BaseAutomation


class HelloWorldAutomation(BaseAutomation):
    """Simple Hello World automation"""

    def __init__(self):
        super().__init__("Hello World Bot")

    def execute(self) -> bool:
        """Execute automation"""
        print("\n" + "=" * 50)
        print("🎉 Hello from Agubot!")
        print("=" * 50)
        print("✅ Automation executed successfully!")
        print("=" * 50 + "\n")
        return True


class PrintInfoAutomation(BaseAutomation):
    """Print system info"""

    def __init__(self):
        super().__init__("System Info")

    def execute(self) -> bool:
        """Execute automation"""
        import platform
        import os
        
        print("\n" + "-" * 50)
        print("📊 System Information")
        print("-" * 50)
        print(f"Platform: {platform.system()} {platform.release()}")
        print(f"Python: {platform.python_version()}")
        print(f"Current User: {os.getenv('USERNAME', 'unknown')}")
        print("-" * 50 + "\n")
        return True


if __name__ == "__main__":
    # Create bot
    bot = Bot(name="BasicExampleBot", debug=True)

    # Add automations
    bot.add_automation(HelloWorldAutomation())
    bot.add_automation(PrintInfoAutomation())

    # Run all automations
    results = bot.run()

    # Print results
    print("\n" + "=" * 50)
    print("📈 Execution Results")
    print("=" * 50)
    print(f"Total automations: {len(results['automations'])}")
    print(f"Successful: {results['success_count']}")
    print(f"Errors: {results['error_count']}")
    print(f"Duration: {results['duration_seconds']:.2f}s")
    print("=" * 50 + "\n")
