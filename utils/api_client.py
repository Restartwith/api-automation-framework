"""
API Client Utility
Handles HTTP requests with retry logic and authentication
"""
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry
from typing import Dict, Any, Optional, Union
import json
import logging
from config.environment import Environment

logger = logging.getLogger(__name__)


class APIClient:
    """API Client with retry logic and authentication support"""
    
    def __init__(self, base_url: Optional[str] = None, auth_type: str = "bearer"):
        """
        Initialize API Client
        
        Args:
            base_url: Base URL for API (defaults to Environment.BASE_URL)
            auth_type: Type of authentication ('bearer', 'api_key', 'basic')
        """
        self.base_url = base_url or Environment.BASE_URL
        self.auth_type = auth_type
        self.session = self._create_session()
        self.headers = Environment.get_auth_headers(auth_type)
    
    def _create_session(self) -> requests.Session:
        """
        Create a requests session with retry strategy
        
        Returns:
            Configured requests.Session object
        """
        session = requests.Session()

        retry_count = max(int(Environment.RETRY_COUNT), 0)
        if retry_count > 0:
            # Configure retry strategy only when explicitly enabled
            retry_kwargs = {
                "total": retry_count,
                "status_forcelist": [429, 500, 502, 503, 504],
                "backoff_factor": max(int(Environment.RETRY_DELAY), 0),
            }

            try:
                retry_strategy = Retry(
                    allowed_methods=["HEAD", "GET", "OPTIONS", "POST", "PUT", "DELETE"],
                    **retry_kwargs,
                )
            except TypeError:
                retry_strategy = Retry(
                    method_whitelist=["HEAD", "GET", "OPTIONS", "POST", "PUT", "DELETE"],
                    **retry_kwargs,
                )

            adapter = HTTPAdapter(max_retries=retry_strategy)
            session.mount("http://", adapter)
            session.mount("https://", adapter)

        return session
    
    def _log_request(self, method: str, url: str, **kwargs):
        """Log request details"""
        logger.info(f"{method} {url}")
        if kwargs.get("json"):
            logger.debug(f"Request body: {json.dumps(kwargs['json'], indent=2)}")
    
    def _log_response(self, response: requests.Response):
        """Log response details"""
        logger.info(f"Status Code: {response.status_code}")
        try:
            logger.debug(f"Response body: {json.dumps(response.json(), indent=2)}")
        except:
            logger.debug(f"Response body: {response.text}")
    
    def get(self, endpoint: str, params: Optional[Dict] = None, 
            headers: Optional[Dict] = None, **kwargs) -> requests.Response:
        """
        Perform GET request
        
        Args:
            endpoint: API endpoint
            params: Query parameters
            headers: Additional headers
            **kwargs: Additional request arguments
            
        Returns:
            Response object
        """
        url = self._build_url(endpoint)
        merged_headers = {**self.headers, **(headers or {})}
        
        self._log_request("GET", url, params=params)
        response = self.session.get(
            url,
            params=params,
            headers=merged_headers,
            timeout=Environment.REQUEST_TIMEOUT,
            **kwargs
        )
        self._log_response(response)
        return response
    
    def post(self, endpoint: str, data: Optional[Union[Dict, str]] = None,
             headers: Optional[Dict] = None, **kwargs) -> requests.Response:
        """
        Perform POST request
        
        Args:
            endpoint: API endpoint
            data: Request body
            headers: Additional headers
            **kwargs: Additional request arguments
            
        Returns:
            Response object
        """
        url = self._build_url(endpoint)
        merged_headers = {**self.headers, **(headers or {})}
        
        self._log_request("POST", url, json=data)
        response = self.session.post(
            url,
            json=data,
            headers=merged_headers,
            timeout=Environment.REQUEST_TIMEOUT,
            **kwargs
        )
        self._log_response(response)
        return response
    
    def put(self, endpoint: str, data: Optional[Union[Dict, str]] = None,
            headers: Optional[Dict] = None, **kwargs) -> requests.Response:
        """
        Perform PUT request
        
        Args:
            endpoint: API endpoint
            data: Request body
            headers: Additional headers
            **kwargs: Additional request arguments
            
        Returns:
            Response object
        """
        url = self._build_url(endpoint)
        merged_headers = {**self.headers, **(headers or {})}
        
        self._log_request("PUT", url, json=data)
        response = self.session.put(
            url,
            json=data,
            headers=merged_headers,
            timeout=Environment.REQUEST_TIMEOUT,
            **kwargs
        )
        self._log_response(response)
        return response
    
    def patch(self, endpoint: str, data: Optional[Union[Dict, str]] = None,
              headers: Optional[Dict] = None, **kwargs) -> requests.Response:
        """
        Perform PATCH request
        
        Args:
            endpoint: API endpoint
            data: Request body
            headers: Additional headers
            **kwargs: Additional request arguments
            
        Returns:
            Response object
        """
        url = self._build_url(endpoint)
        merged_headers = {**self.headers, **(headers or {})}
        
        self._log_request("PATCH", url, json=data)
        response = self.session.patch(
            url,
            json=data,
            headers=merged_headers,
            timeout=Environment.REQUEST_TIMEOUT,
            **kwargs
        )
        self._log_response(response)
        return response
    
    def delete(self, endpoint: str, headers: Optional[Dict] = None, 
               **kwargs) -> requests.Response:
        """
        Perform DELETE request
        
        Args:
            endpoint: API endpoint
            headers: Additional headers
            **kwargs: Additional request arguments
            
        Returns:
            Response object
        """
        url = self._build_url(endpoint)
        merged_headers = {**self.headers, **(headers or {})}
        
        self._log_request("DELETE", url)
        response = self.session.delete(
            url,
            headers=merged_headers,
            timeout=Environment.REQUEST_TIMEOUT,
            **kwargs
        )
        self._log_response(response)
        return response
    
    def _build_url(self, endpoint: str) -> str:
        """Build complete URL from endpoint"""
        return f"{self.base_url.rstrip('/')}/{endpoint.lstrip('/')}"
    
    def close(self):
        """Close the session"""
        self.session.close()
