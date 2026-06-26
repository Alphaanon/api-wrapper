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

### 2. Data Processing Tool (`data_processor.py`)
A versatile data processing utility for CSV and JSON files:
- Load data from CSV or JSON files into Python dictionaries
- Transform records with custom functions
- Filter records based on conditions
- Aggregate data by field with customizable aggregation functions
- Export processed data back to CSV or JSON

**Key Features:**
```python
from data_processor import DataProcessor

processor = DataProcessor()

# Load and process data
records = processor.load_csv("data.csv")
filtered = processor.filter(records, lambda r: float(r.get('amount', 0)) > 100)
result = processor.transform(filtered, lambda r: {**r, 'tax': float(r['amount']) * 0.1})

# Aggregate by category
aggregated = processor.aggregate(result, group_by='category', 
    aggregations={'total': sum, 'count': len})

# Export results
processor.export_json(aggregated, "output.json")
```

### 3. Automation Script (`automation_script.py`)
Workflow automation tools for file management:
- `FileOrganizer`: Automatically organize files by type (documents, images, videos, archives, code)
- `BackupManager`: Create timestamped backups and cleanup old ones

**Key Features:**
```python
from automation_script import FileOrganizer, BackupManager

# Organize messy directory
organizer = FileOrganizer()
counts = organizer.organize_directory("/Downloads", "/Organized")
print(f"Organized: {counts}")  # {'images': 15, 'documents': 3}

# Create automated backups
backup = BackupManager()
path = backup.create_backup("~/important-project", "~/backups")
old_deleted = backup.cleanup_old_backups("~/backups", keep_days=7)
```

## Installation

```bash
pip install httpx tenacity asyncio
```

## Documentation
Each project includes comprehensive docstrings following Google style guide.

---
Built as part of Python Developer freelance portfolio.
