"""
Test suite for Agubot framework
"""

import pytest
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from agubot import Bot, BaseAutomation, AutomationResult


class SimpleAutomation(BaseAutomation):
    """Test automation"""
    
    def __init__(self, should_succeed: bool = True):
        super().__init__("Simple Test Automation")
        self.should_succeed = should_succeed
    
    def execute(self) -> bool:
        return self.should_succeed


class CountingAutomation(BaseAutomation):
    """Automation that counts"""
    
    def __init__(self):
        super().__init__("Counting Automation")
        self.count = 0
    
    def execute(self) -> bool:
        self.count += 1
        return self.count > 0


class TestBot:
    """Test Bot class"""
    
    def test_bot_creation(self):
        """Test creating a bot"""
        bot = Bot(name="TestBot")
        assert bot.name == "TestBot"
        assert len(bot.automations) == 0
    
    def test_add_automation(self):
        """Test adding automation"""
        bot = Bot()
        auto = SimpleAutomation()
        bot.add_automation(auto)
        assert len(bot.automations) == 1
    
    def test_remove_automation(self):
        """Test removing automation"""
        bot = Bot()
        auto = SimpleAutomation()
        bot.add_automation(auto)
        bot.remove_automation(auto)
        assert len(bot.automations) == 0
    
    def test_bot_run_success(self):
        """Test running successful automation"""
        bot = Bot()
        bot.add_automation(SimpleAutomation(should_succeed=True))
        results = bot.run()
        
        assert results["success_count"] == 1
        assert results["error_count"] == 0
        assert results["status"] == "completed"
    
    def test_bot_run_failure(self):
        """Test running failed automation"""
        bot = Bot()
        bot.add_automation(SimpleAutomation(should_succeed=False))
        results = bot.run()
        
        assert results["success_count"] == 0
        # Note: False return doesn't count as error in current implementation
    
    def test_bot_run_multiple(self):
        """Test running multiple automations"""
        bot = Bot()
        bot.add_automation(SimpleAutomation(True))
        bot.add_automation(SimpleAutomation(True))
        bot.add_automation(SimpleAutomation(True))
        
        results = bot.run()
        assert results["success_count"] == 3
        assert len(results["automations"]) == 3


class TestBaseAutomation:
    """Test BaseAutomation class"""
    
    def test_automation_creation(self):
        """Test creating automation"""
        auto = SimpleAutomation()
        assert auto.name == "Simple Test Automation"
        assert auto.enabled is True
    
    def test_automation_execution(self):
        """Test executing automation"""
        auto = SimpleAutomation(should_succeed=True)
        result = auto.execute()
        assert result is True
    
    def test_automation_disable(self):
        """Test disabling automation"""
        auto = SimpleAutomation()
        auto.disable()
        assert auto.enabled is False
    
    def test_automation_enable(self):
        """Test enabling automation"""
        auto = SimpleAutomation()
        auto.disable()
        auto.enable()
        assert auto.enabled is True
    
    def test_automation_execution_count(self):
        """Test execution counter"""
        auto = CountingAutomation()
        auto.run()
        assert auto.execution_count == 1
        auto.run()
        assert auto.execution_count == 2


class TestAutomationResult:
    """Test AutomationResult dataclass"""
    
    def test_result_creation(self):
        """Test creating result"""
        result = AutomationResult(
            success=True,
            message="Test passed"
        )
        assert result.success is True
        assert result.message == "Test passed"
        assert result.timestamp is not None
    
    def test_result_with_data(self):
        """Test result with data"""
        data = {"key": "value"}
        result = AutomationResult(
            success=True,
            message="Done",
            data=data
        )
        assert result.data == data
    
    def test_result_with_error(self):
        """Test result with error"""
        result = AutomationResult(
            success=False,
            message="Failed",
            error="Something went wrong"
        )
        assert result.error == "Something went wrong"


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
