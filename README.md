# Python Developer Portfolio

Showcase projects demonstrating proficiency in API integration, data processing, and automation.

## Projects

### 1. REST API Wrapper Library (`api_wrapper.py`)
A reusable Python library for wrapping external REST APIs with:
- OAuth2.0 Bearer token authentication
- Exponential backoff retry mechanism (using tenacity)
- Rate limiting protection
- Request/response logging
- Type hints and comprehensive docstrings
- Async/await support with httpx

**Key Features:**
```python
# Create a custom API client
class MyAPIClient(BaseAPIClient):
    config = APIConfig(
        base_url="https://api.example.com",
        bearer_token="your-token"
    )
    
    async def get_user(self, user_id: str) -> dict:
        return await self.get(f"/users/{user_id}")

# Use with context manager
async with MyAPIClient(config) as client:
    data = await client.get("/data")
```

### 2. Data Processing Tool (coming soon)
CSV/JSON parser with transformations, filtering, and aggregation capabilities.

### 3. Automation Script (coming soon)
Workflow automation for repetitive tasks.

## Installation

```bash
pip install httpx tenacity asyncio
```

## Documentation
Each project includes comprehensive docstrings following Google style guide.

---
Built as part of Python Developer freelance portfolio.
