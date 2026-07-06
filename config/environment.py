"""
Environment configuration for API Automation Framework
Manages environment variables and API endpoints
"""
import os
from typing import Optional

class Environment:
    """Configuration class for managing environment variables"""
    
    # Base URLs for different environments
    BASE_URL = os.getenv("API_BASE_URL", "https://jsonplaceholder.typicode.com")
    
    # Authentication settings
    API_TOKEN = os.getenv("API_TOKEN", "your-api-token-here")
    API_KEY = os.getenv("API_KEY", "your-api-key-here")
    USERNAME = os.getenv("API_USERNAME", "testuser")
    PASSWORD = os.getenv("API_PASSWORD", "testpass")
    
    # Request settings
    REQUEST_TIMEOUT = int(os.getenv("REQUEST_TIMEOUT", "10"))
    RETRY_COUNT = int(os.getenv("RETRY_COUNT", "0"))
    RETRY_DELAY = int(os.getenv("RETRY_DELAY", "0"))
    
    # Environment name
    ENV_NAME = os.getenv("ENV", "dev")
    
    # Logging settings
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    
    @classmethod
    def get_endpoint(cls, endpoint: str) -> str:
        """
        Construct full API endpoint URL
        
        Args:
            endpoint: API endpoint path (e.g., '/users', '/posts/1')
            
        Returns:
            Full API URL
        """
        return f"{cls.BASE_URL.rstrip('/')}/{endpoint.lstrip('/')}"
    
    @classmethod
    def get_auth_headers(cls, auth_type: str = "bearer") -> dict:
        """
        Get authentication headers based on auth type
        
        Args:
            auth_type: Type of authentication ('bearer', 'api_key', 'basic')
            
        Returns:
            Dictionary with authentication headers
        """
        headers = {
            "Content-Type": "application/json",
            "Accept": "application/json"
        }
        
        if auth_type.lower() == "bearer":
            headers["Authorization"] = f"Bearer {cls.API_TOKEN}"
        elif auth_type.lower() == "api_key":
            headers["X-API-Key"] = cls.API_KEY
        elif auth_type.lower() == "basic":
            import base64
            credentials = base64.b64encode(f"{cls.USERNAME}:{cls.PASSWORD}".encode()).decode()
            headers["Authorization"] = f"Basic {credentials}"
        
        return headers
