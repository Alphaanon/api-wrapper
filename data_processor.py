"""
Data Processing Tool - CSV/JSON parser with transformations
"""
import csv
import json
from typing import Dict, List, Any, Callable, Optional

class DataProcessor:
    def __init__(self):
        pass
    
    def load_csv(self, filepath: str) -> List[Dict[str, Any]]:
        """Load CSV file into list of dictionaries."""
        records = []
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                records.append(dict(row))
        return records
    
    def load_json(self, filepath: str) -> List[Dict[str, Any]]:
        """Load JSON file into list of dictionaries."""
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        return data if isinstance(data, list) else [data]
    
    def transform(self, records: List[Dict], func: Callable[[Dict], Dict]) -> List[Dict]:
        """Apply transformation function to each record."""
        return [func(record) for record in records]
    
    def filter(self, records: List[Dict], condition: Callable[[Dict], bool]) -> List[Dict]:
        """Filter records based on condition."""
        return [r for r in records if condition(r)]
    
    def aggregate(self, records: List[Dict], group_by: str, aggregations: Dict[str, Callable]) -> Dict:
        """Aggregate records by field."""
        groups = {}
        for record in records:
            key = record.get(group_by)
            if key not in groups:
                groups[key] = []
            groups[key].append(record)
        result = {}
        for k, recs in groups.items():
            result[k] = {f: agg([r.get(f, 0) for r in recs]) for f, agg in aggregations.items()}
        return result
    
    def export_csv(self, records: List[Dict], filepath: str) -> None:
        """Export records to CSV."""
        if not records:
            raise ValueError("No records")
        with open(filepath, 'w', newline='', encoding='utf-8') as f:
            writer = csv.DictWriter(f, fieldnames=records[0].keys())
            writer.writeheader()
            writer.writerows(records)
    
    def export_json(self, records: List[Dict], filepath: str) -> None:
        """Export records to JSON."""
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(records, f, indent=2)

if __name__ == "__main__":
    print("Data Processing Tool loaded")
