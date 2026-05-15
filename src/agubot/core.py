"""
Core Bot engine for running automations
"""

from typing import List, Dict, Any, Optional
from datetime import datetime
from loguru import logger
import json


class Bot:
    """Main Bot class for managing automations"""

    def __init__(self, name: str = "AguBot", debug: bool = False):
        """
        Initialize the Bot

        Args:
            name: Bot name
            debug: Enable debug mode
        """
        self.name = name
        self.debug = debug
        self.automations = []
        self.results = []
        
        if debug:
            logger.enable("agubot")
        
        logger.info(f"🤖 {self.name} initialized")

    def add_automation(self, automation):
        """Add an automation to the bot"""
        self.automations.append(automation)
        logger.info(f"✅ Automation added: {automation.name}")
        return self

    def remove_automation(self, automation):
        """Remove an automation from the bot"""
        self.automations.remove(automation)
        logger.info(f"❌ Automation removed: {automation.name}")
        return self

    def run(self) -> Dict[str, Any]:
        """
        Run all automations sequentially

        Returns:
            Dictionary with results
        """
        logger.info(f"🚀 Starting {self.name}...")
        start_time = datetime.now()
        
        results = {
            "bot_name": self.name,
            "start_time": start_time.isoformat(),
            "automations": [],
            "success_count": 0,
            "error_count": 0,
        }

        for automation in self.automations:
            try:
                logger.info(f"⚙️  Running: {automation.name}")
                result = automation.execute()
                
                results["automations"].append({
                    "name": automation.name,
                    "status": "success",
                    "result": result,
                })
                results["success_count"] += 1
                logger.info(f"✅ {automation.name} completed")
                
            except Exception as e:
                error_msg = str(e)
                logger.error(f"❌ {automation.name} failed: {error_msg}")
                
                results["automations"].append({
                    "name": automation.name,
                    "status": "error",
                    "error": error_msg,
                })
                results["error_count"] += 1

        end_time = datetime.now()
        duration = (end_time - start_time).total_seconds()
        
        results["end_time"] = end_time.isoformat()
        results["duration_seconds"] = duration
        results["status"] = "completed"

        logger.info(
            f"✨ {self.name} finished in {duration:.2f}s - "
            f"Success: {results['success_count']}, "
            f"Errors: {results['error_count']}"
        )

        self.results.append(results)
        return results

    def get_results(self) -> List[Dict[str, Any]]:
        """Get all execution results"""
        return self.results

    def to_json(self) -> str:
        """Export results as JSON"""
        return json.dumps(self.results, indent=2, default=str)

    def __str__(self):
        return (
            f"Bot(name={self.name}, "
            f"automations={len(self.automations)}, "
            f"executions={len(self.results)})"
        )
