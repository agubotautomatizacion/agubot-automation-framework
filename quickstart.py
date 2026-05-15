#!/usr/bin/env python
"""
Quick start script for Agubot
"""

import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from agubot import Bot, BaseAutomation


def main():
    """Main entry point"""
    print("\n" + "=" * 60)
    print("🤖 Welcome to Agubot Automation Framework!")
    print("=" * 60)
    
    print("\n📚 Available examples:")
    print("  1. Basic example:         python examples/example_basic.py")
    print("  2. API integration:       python examples/example_api_sync.py")
    print("  3. Scheduled tasks:       python examples/example_scheduler.py")
    print("  4. Webhook handling:      python examples/example_webhook.py")
    
    print("\n📖 Documentation:")
    print("  - Setup guide:            docs/SETUP.md")
    print("  - Developer guide:        docs/GUIDE.md")
    print("  - Contributing:           CONTRIBUTING.md")
    
    print("\n🚀 Quick start:")
    print("  1. Install dependencies:  pip install -r requirements.txt")
    print("  2. Run a test:            python examples/example_basic.py")
    print("  3. Create your automation and run it!")
    
    print("\n" + "=" * 60)
    print("✨ Happy automating! ✨")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
