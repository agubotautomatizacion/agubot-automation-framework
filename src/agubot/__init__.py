"""
Agubot Automation Framework
A modern and modular automation suite
"""

__version__ = "1.0.0"
__author__ = "Agubot"
__email__ = "contact@agubot.com"
__url__ = "https://github.com/tu-usuario/agubot-automation-framework"

from .core import Bot
from .automations import BaseAutomation, AutomationResult

__all__ = [
    "Bot",
    "BaseAutomation",
    "AutomationResult",
]
