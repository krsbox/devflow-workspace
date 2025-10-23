"""
Queryable Mixin - Reusable Pattern

Confidence: 90% (Gold Tier)
Sources: fast-review-tool (knowledge_query.py)

A reusable query interface pattern for any data collection.
This pattern is extracted and generalized for use across all components.

Pattern: Flexible querying with multiple filter types
"""

from typing import Any, List, Dict, Callable, Optional, Union
from abc import ABC, abstractmethod


class Queryable(ABC):
    """
    Mixin class that provides query capabilities to any data collection.
    
    Usage:
        class MyData(Queryable):
            def __init__(self):
                self.items = []
            
            def get_data(self):
                return self.items
        
        data = MyData()
        results = data.query_by_field("status", "active")
    
    Confidence: 90% (extracted from fast-review-tool)
    """

    @abstractmethod
    def get_data(self) -> List[Dict[str, Any]]:
        """
        Get the data collection to query.
        Must be implemented by subclass.
        
        Returns:
            List of dictionaries representing data items
        """
        pass

    def query_by_field(
        self,
        field: str,
        value: Any,
        exact: bool = True
    ) -> List[Dict[str, Any]]:
        """
        Query by a specific field value.
        
        Args:
            field: Field name to query
            value: Value to match
            exact: If True, exact match; if False, substring match for strings
            
        Returns:
            List of matching items
        """
        data = self.get_data()
        
        if exact:
            return [item for item in data if item.get(field) == value]
        else:
            # Substring match for strings
            if isinstance(value, str):
                value_lower = value.lower()
                return [
                    item for item in data
                    if isinstance(item.get(field), str) and
                    value_lower in item.get(field, "").lower()
                ]
            return [item for item in data if item.get(field) == value]

    def query_by_range(
        self,
        field: str,
        min_value: Optional[Any] = None,
        max_value: Optional[Any] = None
    ) -> List[Dict[str, Any]]:
        """
        Query by a field value range.
        
        Args:
            field: Field name to query
            min_value: Minimum value (inclusive), None for no minimum
            max_value: Maximum value (inclusive), None for no maximum
            
        Returns:
            List of matching items
        """
        data = self.get_data()
        results = []
        
        for item in data:
            value = item.get(field)
            if value is None:
                continue
            
            if min_value is not None and value < min_value:
                continue
            if max_value is not None and value > max_value:
                continue
            
            results.append(item)
        
        return results

    def query_by_fields(
        self,
        conditions: Dict[str, Any],
        match_all: bool = True
    ) -> List[Dict[str, Any]]:
        """
        Query by multiple field conditions.
        
        Args:
            conditions: Dictionary of field:value pairs
            match_all: If True, all conditions must match (AND);
                      if False, any condition can match (OR)
            
        Returns:
            List of matching items
        """
        data = self.get_data()
        results = []
        
        for item in data:
            if match_all:
                # AND logic - all conditions must match
                if all(item.get(field) == value for field, value in conditions.items()):
                    results.append(item)
            else:
                # OR logic - any condition can match
                if any(item.get(field) == value for field, value in conditions.items()):
                    results.append(item)
        
        return results

    def query_by_predicate(
        self,
        predicate: Callable[[Dict[str, Any]], bool]
    ) -> List[Dict[str, Any]]:
        """
        Query using a custom predicate function.
        
        Args:
            predicate: Function that takes an item and returns True if it matches
            
        Returns:
            List of matching items
        """
        data = self.get_data()
        return [item for item in data if predicate(item)]

    def search(
        self,
        query: str,
        fields: Optional[List[str]] = None,
        case_sensitive: bool = False
    ) -> List[Dict[str, Any]]:
        """
        Full-text search across specified fields or all string fields.
        
        Args:
            query: Search term
            fields: List of field names to search, None for all string fields
            case_sensitive: Whether search is case-sensitive
            
        Returns:
            List of matching items
        """
        data = self.get_data()
        results = []
        
        search_term = query if case_sensitive else query.lower()
        
        for item in data:
            # Determine which fields to search
            if fields:
                search_fields = fields
            else:
                # Search all string fields
                search_fields = [k for k, v in item.items() if isinstance(v, str)]
            
            # Check if query matches any field
            for field in search_fields:
                value = item.get(field)
                if not isinstance(value, str):
                    continue
                
                check_value = value if case_sensitive else value.lower()
                if search_term in check_value:
                    results.append(item)
                    break  # Don't add same item multiple times
        
        return results

    def filter_by_tags(
        self,
        tags: List[str],
        match_all: bool = False,
        tag_field: str = "tags"
    ) -> List[Dict[str, Any]]:
        """
        Filter items by tags.
        
        Args:
            tags: List of tags to filter by
            match_all: If True, item must have all tags;
                      if False, item must have at least one tag
            tag_field: Name of the field containing tags
            
        Returns:
            List of matching items
        """
        data = self.get_data()
        results = []
        
        for item in data:
            item_tags = item.get(tag_field, [])
            if not isinstance(item_tags, list):
                continue
            
            if match_all:
                # Item must have all specified tags
                if all(tag in item_tags for tag in tags):
                    results.append(item)
            else:
                # Item must have at least one specified tag
                if any(tag in item_tags for tag in tags):
                    results.append(item)
        
        return results

    def sort_by(
        self,
        field: str,
        reverse: bool = False,
        items: Optional[List[Dict[str, Any]]] = None
    ) -> List[Dict[str, Any]]:
        """
        Sort items by a field.
        
        Args:
            field: Field name to sort by
            reverse: If True, sort in descending order
            items: Optional list of items to sort, None to sort all data
            
        Returns:
            Sorted list of items
        """
        data = items if items is not None else self.get_data()
        
        try:
            return sorted(
                data,
                key=lambda x: x.get(field, 0),  # Default to 0 for missing values
                reverse=reverse
            )
        except TypeError:
            # If comparison fails, return unsorted
            return data

    def paginate(
        self,
        items: List[Dict[str, Any]],
        page: int = 1,
        page_size: int = 10
    ) -> Dict[str, Any]:
        """
        Paginate results.
        
        Args:
            items: List of items to paginate
            page: Page number (1-indexed)
            page_size: Number of items per page
            
        Returns:
            Dictionary with pagination info and items
        """
        total_items = len(items)
        total_pages = (total_items + page_size - 1) // page_size  # Ceiling division
        
        # Validate page number
        page = max(1, min(page, total_pages)) if total_pages > 0 else 1
        
        # Calculate slice indices
        start_idx = (page - 1) * page_size
        end_idx = start_idx + page_size
        
        return {
            "items": items[start_idx:end_idx],
            "page": page,
            "page_size": page_size,
            "total_items": total_items,
            "total_pages": total_pages,
            "has_next": page < total_pages,
            "has_prev": page > 1
        }

    def aggregate(
        self,
        field: str,
        operation: str = "count"
    ) -> Union[int, float, Dict[Any, int]]:
        """
        Perform aggregation on a field.
        
        Args:
            field: Field name to aggregate
            operation: Operation to perform (count, sum, avg, min, max, group)
            
        Returns:
            Aggregation result
        """
        data = self.get_data()
        values = [item.get(field) for item in data if field in item]
        
        if operation == "count":
            return len(values)
        elif operation == "sum":
            return sum(v for v in values if isinstance(v, (int, float)))
        elif operation == "avg":
            numeric_values = [v for v in values if isinstance(v, (int, float))]
            return sum(numeric_values) / len(numeric_values) if numeric_values else 0
        elif operation == "min":
            return min(values) if values else None
        elif operation == "max":
            return max(values) if values else None
        elif operation == "group":
            # Group by unique values and count
            groups: Dict[Any, int] = {}
            for value in values:
                groups[value] = groups.get(value, 0) + 1
            return groups
        else:
            raise ValueError(f"Unknown operation: {operation}")

    def get_statistics(self) -> Dict[str, Any]:
        """
        Get basic statistics about the data.
        
        Returns:
            Dictionary with statistics
        """
        data = self.get_data()
        
        if not data:
            return {"total": 0}
        
        # Get all field names
        all_fields = set()
        for item in data:
            all_fields.update(item.keys())
        
        stats = {
            "total": len(data),
            "fields": list(all_fields),
            "field_count": len(all_fields)
        }
        
        return stats


# ==================== Example Usage ====================

class ExampleDataStore(Queryable):
    """Example implementation of Queryable."""
    
    def __init__(self):
        self.data = [
            {"id": 1, "name": "Item 1", "category": "A", "score": 85, "tags": ["important", "urgent"]},
            {"id": 2, "name": "Item 2", "category": "B", "score": 92, "tags": ["important"]},
            {"id": 3, "name": "Item 3", "category": "A", "score": 78, "tags": ["urgent"]},
            {"id": 4, "name": "Item 4", "category": "C", "score": 95, "tags": ["important", "reviewed"]},
        ]
    
    def get_data(self) -> List[Dict[str, Any]]:
        return self.data


if __name__ == "__main__":
    # Example usage
    store = ExampleDataStore()
    
    # Query by field
    print("Category A items:", store.query_by_field("category", "A"))
    
    # Query by range
    print("High scores (>90):", store.query_by_range("score", min_value=90))
    
    # Search
    print("Search 'Item':", store.search("Item"))
    
    # Filter by tags
    print("Important items:", store.filter_by_tags(["important"]))
    
    # Sort
    print("Sorted by score:", store.sort_by("score", reverse=True))
    
    # Statistics
    print("Statistics:", store.get_statistics())
