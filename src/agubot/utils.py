"""
Utility functions for automations
"""

import os
import json
from typing import Any, Dict, Optional
from datetime import datetime
import requests
from loguru import logger


class ConfigManager:
    """Manage configuration from env files"""

    @staticmethod
    def get(key: str, default: Any = None) -> Any:
        """Get config value from environment"""
        return os.getenv(key, default)

    @staticmethod
    def get_required(key: str) -> str:
        """Get required config value"""
        value = os.getenv(key)
        if value is None:
            raise ValueError(f"Required config '{key}' not found")
        return value


class APIClient:
    """Simple HTTP client for API calls"""

    def __init__(self, base_url: str = None, timeout: int = 30):
        """
        Initialize API client

        Args:
            base_url: Base URL for requests
            timeout: Request timeout in seconds
        """
        self.base_url = base_url or ""
        self.timeout = timeout

    def get(self, endpoint: str, **kwargs) -> Dict[str, Any]:
        """GET request"""
        url = self.base_url + endpoint if self.base_url else endpoint
        response = requests.get(url, timeout=self.timeout, **kwargs)
        response.raise_for_status()
        return response.json()

    def post(self, endpoint: str, data: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """POST request"""
        url = self.base_url + endpoint if self.base_url else endpoint
        response = requests.post(url, json=data, timeout=self.timeout, **kwargs)
        response.raise_for_status()
        return response.json()

    def put(self, endpoint: str, data: Dict[str, Any], **kwargs) -> Dict[str, Any]:
        """PUT request"""
        url = self.base_url + endpoint if self.base_url else endpoint
        response = requests.put(url, json=data, timeout=self.timeout, **kwargs)
        response.raise_for_status()
        return response.json()

    def delete(self, endpoint: str, **kwargs) -> Dict[str, Any]:
        """DELETE request"""
        url = self.base_url + endpoint if self.base_url else endpoint
        response = requests.delete(url, timeout=self.timeout, **kwargs)
        response.raise_for_status()
        try:
            return response.json()
        except:
            return {"status": "deleted"}


class DataProcessor:
    """Utility for data processing"""

    @staticmethod
    def flatten(data: Dict[str, Any], parent_key: str = "", sep: str = "_") -> Dict:
        """Flatten nested dictionary"""
        items = []
        for k, v in data.items():
            new_key = f"{parent_key}{sep}{k}" if parent_key else k
            if isinstance(v, dict):
                items.extend(
                    DataProcessor.flatten(v, new_key, sep=sep).items()
                )
            else:
                items.append((new_key, v))
        return dict(items)

    @staticmethod
    def batch(data: list, size: int) -> list:
        """Split list into batches"""
        return [data[i : i + size] for i in range(0, len(data), size)]

    @staticmethod
    def filter_dict(data: Dict, keys: list) -> Dict:
        """Filter dictionary by keys"""
        return {k: v for k, v in data.items() if k in keys}


class Logger:
    """Logging utility"""

    @staticmethod
    def info(message: str):
        """Log info"""
        logger.info(message)

    @staticmethod
    def error(message: str):
        """Log error"""
        logger.error(message)

    @staticmethod
    def debug(message: str):
        """Log debug"""
        logger.debug(message)

    @staticmethod
    def warning(message: str):
        """Log warning"""
        logger.warning(message)
