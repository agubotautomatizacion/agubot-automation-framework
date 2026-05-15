"""
Example 3: Scheduled Tasks
Run automations on a schedule
"""

import sys
from pathlib import Path
from datetime import datetime
import time

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from agubot import BaseAutomation, ScheduledAutomation


class PeriodicTask(BaseAutomation):
    """Task that runs periodically"""

    def __init__(self, interval_seconds: int = 5):
        super().__init__("Periodic Task")
        self.interval = interval_seconds
        self.last_execution = None

    def execute(self) -> bool:
        """Execute periodic task"""
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"⏰ Task executed at {now}")
        self.last_execution = now
        return True

    def is_due(self) -> bool:
        """Check if task is due"""
        if self.last_execution is None:
            return True
        
        # In real scenario, check against last execution time
        return True


class MonitoringTask(BaseAutomation):
    """Monitor system resources"""

    def __init__(self):
        super().__init__("System Monitor")

    def execute(self) -> bool:
        """Monitor system"""
        import psutil
        
        print("\n" + "-" * 40)
        print("📊 System Monitoring")
        print("-" * 40)
        
        try:
            # CPU usage
            cpu_percent = psutil.cpu_percent(interval=1)
            print(f"CPU Usage: {cpu_percent}%")
            
            # Memory usage
            memory = psutil.virtual_memory()
            print(f"Memory: {memory.percent}% used")
            
            print("-" * 40 + "\n")
            return True
        except ImportError:
            print("Note: Install psutil for real monitoring: pip install psutil")
            return True
        except Exception as e:
            print(f"Error: {e}")
            return False


class DataBackupTask(BaseAutomation):
    """Backup data periodically"""

    def __init__(self):
        super().__init__("Data Backup")

    def execute(self) -> bool:
        """Perform backup"""
        import shutil
        from pathlib import Path
        
        try:
            backup_dir = Path(__file__).parent / "backups"
            backup_dir.mkdir(exist_ok=True)
            
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            backup_file = backup_dir / f"backup_{timestamp}.json"
            
            # Simulate backup
            backup_file.write_text('{"status": "backup completed"}')
            
            print(f"✅ Backup created: {backup_file.name}")
            return True
        except Exception as e:
            print(f"❌ Backup failed: {e}")
            return False


if __name__ == "__main__":
    print("\n" + "=" * 50)
    print("⏰ Scheduled Tasks Example")
    print("=" * 50)
    print("Note: In production, use APScheduler for real scheduling\n")

    tasks = [
        PeriodicTask(interval_seconds=5),
        MonitoringTask(),
        DataBackupTask(),
    ]

    # Run each task once for demo
    for task in tasks:
        try:
            print(f"\n🚀 Running {task.name}...")
            success = task.execute()
            print(f"{'✅' if success else '❌'} {task.name} completed")
        except Exception as e:
            print(f"❌ Error: {e}")

    print("\n" + "=" * 50)
    print("✨ Demo completed!")
    print("For real scheduling, implement with APScheduler")
    print("=" * 50 + "\n")
