"""
Base classes for creating automations
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional
from datetime import datetime
from dataclasses import dataclass, asdict


@dataclass
class AutomationResult:
    """Result of an automation execution"""
    success: bool
    message: str
    data: Optional[Dict[str, Any]] = None
    error: Optional[str] = None
    timestamp: datetime = None

    def __post_init__(self):
        if self.timestamp is None:
            self.timestamp = datetime.now()

    def to_dict(self) -> Dict[str, Any]:
        """Convert to dictionary"""
        data = asdict(self)
        data["timestamp"] = self.timestamp.isoformat()
        return data


class BaseAutomation(ABC):
    """Base class for all automations"""

    def __init__(self, name: str = None):
        """
        Initialize automation

        Args:
            name: Automation name (defaults to class name)
        """
        self.name = name or self.__class__.__name__
        self.enabled = True
        self.last_run = None
        self.execution_count = 0

    @abstractmethod
    def execute(self) -> bool:
        """
        Execute the automation logic

        Returns:
            True if successful, False otherwise
        """
        pass

    def before_execute(self):
        """Called before execute()"""
        pass

    def after_execute(self):
        """Called after execute()"""
        pass

    def run(self) -> bool:
        """Complete automation lifecycle"""
        if not self.enabled:
            return False

        try:
            self.before_execute()
            result = self.execute()
            self.after_execute()
            
            self.last_run = datetime.now()
            self.execution_count += 1
            
            return result
        except Exception as e:
            raise RuntimeError(f"Automation '{self.name}' failed: {str(e)}")

    def disable(self):
        """Disable automation"""
        self.enabled = False

    def enable(self):
        """Enable automation"""
        self.enabled = True

    def __str__(self):
        return (
            f"{self.name}(enabled={self.enabled}, "
            f"runs={self.execution_count})"
        )


class ScheduledAutomation(BaseAutomation):
    """Base class for scheduled automations"""

    def __init__(self, name: str = None, schedule_expression: str = None):
        """
        Initialize scheduled automation

        Args:
            name: Automation name
            schedule_expression: Cron or schedule expression
        """
        super().__init__(name)
        self.schedule_expression = schedule_expression

    def get_schedule(self) -> str:
        """Get schedule expression"""
        return self.schedule_expression


class WebhookAutomation(BaseAutomation):
    """Base class for webhook-triggered automations"""

    def __init__(self, name: str = None, endpoint: str = None):
        """
        Initialize webhook automation

        Args:
            name: Automation name
            endpoint: Webhook endpoint path
        """
        super().__init__(name)
        self.endpoint = endpoint or f"/{self.name.lower()}"

    def get_endpoint(self) -> str:
        """Get webhook endpoint"""
        return self.endpoint

    def handle_webhook(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Handle incoming webhook

        Args:
            data: Webhook payload

        Returns:
            Response data
        """
        result = self.execute()
        return {"success": result, "automation": self.name}
