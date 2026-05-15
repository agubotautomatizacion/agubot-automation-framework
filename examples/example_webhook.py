"""
Example 4: Webhook Integration
Handle HTTP webhooks with Flask
"""

import sys
from pathlib import Path
import json

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from agubot import WebhookAutomation


class SlackNotificationAutomation(WebhookAutomation):
    """Handle Slack webhook events"""

    def __init__(self):
        super().__init__(
            name="Slack Notification Handler",
            endpoint="/webhooks/slack"
        )

    def execute(self) -> bool:
        """Process webhook"""
        print("\n📨 Processing Slack webhook...")
        # Process logic here
        return True


class GithubWebhookAutomation(WebhookAutomation):
    """Handle GitHub webhook events"""

    def __init__(self):
        super().__init__(
            name="GitHub Event Handler",
            endpoint="/webhooks/github"
        )

    def execute(self) -> bool:
        """Process webhook"""
        print("\n📨 Processing GitHub webhook...")
        # Process logic here
        return True


class DataProcessingWebhook(WebhookAutomation):
    """Process incoming data via webhook"""

    def __init__(self):
        super().__init__(
            name="Data Processing Webhook",
            endpoint="/webhooks/process"
        )
        self.data_queue = []

    def execute(self) -> bool:
        """Process webhook data"""
        print("\n🔄 Processing data webhook...")
        print(f"Queue size: {len(self.data_queue)} items")
        return True


def create_flask_app():
    """Create Flask app with webhook endpoints"""
    try:
        from flask import Flask, request, jsonify
        
        app = Flask(__name__)
        webhooks = {
            "/webhooks/slack": SlackNotificationAutomation(),
            "/webhooks/github": GithubWebhookAutomation(),
            "/webhooks/process": DataProcessingWebhook(),
        }

        @app.route('/health', methods=['GET'])
        def health():
            return jsonify({"status": "healthy"}), 200

        @app.route('/webhooks/slack', methods=['POST'])
        def slack_webhook():
            data = request.json
            webhook = webhooks["/webhooks/slack"]
            result = webhook.handle_webhook(data)
            return jsonify(result), 200

        @app.route('/webhooks/github', methods=['POST'])
        def github_webhook():
            data = request.json
            webhook = webhooks["/webhooks/github"]
            result = webhook.handle_webhook(data)
            return jsonify(result), 200

        @app.route('/webhooks/process', methods=['POST'])
        def process_webhook():
            data = request.json
            webhook = webhooks["/webhooks/process"]
            result = webhook.handle_webhook(data)
            return jsonify(result), 200

        return app
    except ImportError:
        print("Flask not installed. Install with: pip install flask")
        return None


if __name__ == "__main__":
    print("\n" + "=" * 50)
    print("🪝 Webhook Integration Example")
    print("=" * 50)

    app = create_flask_app()
    
    if app:
        print("\n✅ Flask app created successfully!")
        print("\nAvailable endpoints:")
        print("  - GET /health (health check)")
        print("  - POST /webhooks/slack (Slack events)")
        print("  - POST /webhooks/github (GitHub events)")
        print("  - POST /webhooks/process (Data processing)")
        
        print("\nTo run:")
        print("  FLASK_APP=example_webhook.py flask run")
        print("\nTest with:")
        print("  curl -X POST http://localhost:5000/webhooks/slack \\")
        print('    -H "Content-Type: application/json" \\')
        print('    -d \'{"event": "test"}\'')
    else:
        print("❌ Could not create Flask app")

    print("\n" + "=" * 50 + "\n")
