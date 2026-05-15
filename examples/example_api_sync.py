"""
Example 2: API Integration
Sync data between two APIs
"""

import sys
from pathlib import Path
import json

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from agubot import Bot, BaseAutomation
from agubot.utils import APIClient, DataProcessor


class FetchJSONPlaceholderAutomation(BaseAutomation):
    """Fetch data from JSONPlaceholder API"""

    def __init__(self):
        super().__init__("Fetch JSONPlaceholder Users")
        self.client = APIClient(base_url="https://jsonplaceholder.typicode.com")
        self.users = []

    def execute(self) -> bool:
        """Fetch users from API"""
        try:
            print("\n📡 Fetching users from JSONPlaceholder...")
            self.users = self.client.get("/users?_limit=5")
            
            print(f"✅ Fetched {len(self.users)} users:")
            for user in self.users:
                print(f"  - {user['name']} ({user['email']})")
            
            return True
        except Exception as e:
            print(f"❌ Error: {e}")
            return False


class ProcessDataAutomation(BaseAutomation):
    """Process and transform fetched data"""

    def __init__(self, users_data: list = None):
        super().__init__("Process User Data")
        self.users_data = users_data or []

    def execute(self) -> bool:
        """Process data"""
        if not self.users_data:
            print("⚠️  No user data to process")
            return False

        print("\n🔄 Processing user data...")
        
        # Extract relevant fields
        processed = []
        for user in self.users_data:
            processed.append({
                "id": user["id"],
                "name": user["name"],
                "email": user["email"],
                "company": user.get("company", {}).get("name", "N/A")
            })

        print(f"✅ Processed {len(processed)} users:")
        for user in processed:
            print(f"  - {user['name']} works at {user['company']}")

        return True


class SaveResultsAutomation(BaseAutomation):
    """Save results to file"""

    def __init__(self, data: list = None):
        super().__init__("Save Results")
        self.data = data or []

    def execute(self) -> bool:
        """Save to JSON file"""
        if not self.data:
            print("⚠️  No data to save")
            return False

        try:
            output_file = Path(__file__).parent / "results.json"
            
            with open(output_file, "w") as f:
                json.dump(self.data, f, indent=2)
            
            print(f"\n💾 Results saved to {output_file}")
            return True
        except Exception as e:
            print(f"❌ Error saving: {e}")
            return False


if __name__ == "__main__":
    # Create bot
    bot = Bot(name="APIIntegrationBot")

    # First automation: Fetch data
    fetch_automation = FetchJSONPlaceholderAutomation()
    bot.add_automation(fetch_automation)

    # Run fetch first to get data
    print("\n" + "=" * 50)
    print("🤖 API Integration Example")
    print("=" * 50)
    fetch_automation.execute()

    # Add processing automations with fetched data
    bot.add_automation(ProcessDataAutomation(fetch_automation.users))
    bot.add_automation(SaveResultsAutomation(fetch_automation.users))

    # Run remaining automations
    results = bot.run()

    print("\n" + "=" * 50)
    print("✨ Pipeline completed!")
    print("=" * 50)
