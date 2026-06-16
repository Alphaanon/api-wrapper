"""
REST API Wrapper Library

A reusable Python library for wrapping external REST APIs with:
- OAuth2.0 Bearer token authentication
- Exponential backoff retry mechanism
- Rate limiting handling
- Request/response logging
- Type hints and comprehensive docstrings
"""

import time
import logging
from typing import Dict, Any, Optional, Callable, List
from dataclasses import dataclass
from abc import ABC, abstractmethod
import httpx
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@dataclass
class APIConfig:
    """Configuration for API client."""
    base_url: str
    api_key: Optional[str] = None
    bearer_token: Optional[str] = None
    timeout: float = 30.0
    max_retries: int = 3
    retry_delay: float = 1.0
    rate_limit_per_minute: int = 60


class APIError(Exception):
    """Base exception for API errors."""
    pass


class AuthError(APIError):
    """Authentication failed."""
    pass


class RateLimitError(APIError):
    """Rate limit exceeded."""
    pass


class RequestError(APIError):
    """Request failed."""
    pass


class BaseAPIClient(ABC):
    """
    Abstract base class for API clients.
    
    Provides common functionality:
    - Authentication handling
    - Retry logic with exponential backoff
    - Rate limiting protection
    - Request/response logging
    
    Example:
        ```python
        class MyAPIClient(BaseAPIClient):
            config = APIConfig(base_url="https://api.example.com")
            
            async def get_data(self, id: str) -> dict:
                return await self.request("GET", f"/data/{id}")
        ```
    """
    
    config: APIConfig
    client: Optional[httpx.AsyncClient] = None
    _request_timestamps: List[float] = None
    
    def __init__(self, config: APIConfig):
        self.config = config
        self._request_timestamps = []
        logger.info(f"Initializing {self.__class__.__name__} for {config.base_url}")
    
    async def __aenter__(self):
        """Async context manager entry."""
        await self.connect()
        return self
    
    async def __aexit__(self, exc_type, exc_val, exc_tb):
        """Async context manager exit."""
        await self.close()
    
    async def connect(self):
        """Initialize HTTP client connection."""
        headers = {"User-Agent": "python-api-wrapper/1.0", "Accept": "application/json"}
        if self.config.api_key:
            headers["Authorization"] = f"Bearer {self.config.bearer_token or self.config.api_key}"
        
        self.client = httpx.AsyncClient(
            base_url=self.config.base_url,
            headers=headers,
            timeout=self.config.timeout
        )
    
    async def close(self):
        """Close HTTP client connection."""
        if self.client:
            await self.client.aclose()
            self.client = None
    
    def _check_rate_limit(self) -> bool:
        """Check if we're within rate limits."""
        now = time.time()
        # Remove timestamps older than 1 minute
        self._request_timestamps = [
            ts for ts in self._request_timestamps 
            if now - ts < 60.0
        ]
        return len(self._request_timestamps) < self.config.rate_limit_per_minute
    
    async def _respect_rate_limit(self):
        """Wait if we've hit rate limits."""
        while not self._check_rate_limit():
            wait_time = 60.0 - (time.time() - self._request_timestamps[0])
            logger.info(f"Rate limit reached, waiting {wait_time:.1f}s")
            await asyncio.sleep(max(0.1, wait_time))
    
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=30),
        retry=retry_if_exception_type((RequestError, httpx.NetworkError)),
        reraise=True
    )
    async def request(
        self,
        method: str,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        json_data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None
    ) -> Dict[str, Any]:
        """
        Make an HTTP request with retry logic and rate limiting.
        
        Args:
            method: HTTP method (GET, POST, PUT, DELETE)
            endpoint: API endpoint path
            params: Query parameters
            json_data: JSON payload for POST/PUT requests
            headers: Additional headers to include
            
        Returns:
            Parsed JSON response as dictionary
            
        Raises:
            AuthError: When authentication fails (401/403)
            RateLimitError: When rate limit is hit (429)
            RequestError: For other HTTP errors or network issues
            
        Example:
            ```python
            async with MyAPIClient(config) as client:
                data = await client.request("GET", "/users/123")
                print(data["name"])
            ```
        """
        import asyncio  # Import here to avoid issues in sync contexts
        
        logger.info(f"{method} {endpoint}")
        await self._respect_rate_limit()
        self._request_timestamps.append(time.time())
        
        if not self.client:
            await self.connect()
        
        try:
            response = await self.client.request(
                method=method,
                url=endpoint.lstrip("/"),
                params=params,
                json=json_data,
                headers=headers or {}
            )
            
            # Log response
            logger.debug(f"Response: {response.status_code} in {response.elapsed.total_seconds():.2f}s")
            
            if response.status_code == 401:
                raise AuthError("Authentication failed - invalid token or credentials")
            elif response.status_code == 403:
                raise AuthError("Forbidden - insufficient permissions")
            elif response.status_code == 429:
                retry_after = int(response.headers.get("Retry-After", 60))
                logger.warning(f"Rate limit exceeded, waiting {retry_after}s")
                await asyncio.sleep(retry_after)
                raise RateLimitError(f"Rate limit hit, retry after {retry_after}s")
            elif response.status_code >= 400:
                error_text = response.text[:200] if response.text else "No content"
                raise RequestError(f"HTTP {response.status_code}: {error_text}")
            
            return response.json()
            
        except httpx.NetworkError as e:
            logger.error(f"Network error: {e}")
            raise
    
    async def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Make a GET request."""
        return await self.request("GET", endpoint, params=params)
    
    async def post(
        self,
        endpoint: str,
        json_data: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """Make a POST request."""
        return await self.request("POST", endpoint, json_data=json_data)
    
    async def put(
        self,
        endpoint: str,
        json_data: Optional[Dict[str, Any]] = None
    ) -> Dict[str, Any]:
        """Make a PUT request."""
        return await self.request("PUT", endpoint, json_data=json_data)
    
    async def delete(self, endpoint: str) -> Dict[str, Any]:
        """Make a DELETE request."""
        return await self.request("DELETE", endpoint)


if __name__ == "__main__":
    # Example usage when run directly
    print("API Wrapper Library loaded successfully")
    print("Import BaseAPIClient and create your own client subclass")
