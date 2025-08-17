from typing import Any, Dict, List
from datetime import datetime, timedelta
import json


def format_datetime(dt: datetime) -> str:
    """Format datetime for API responses."""
    return dt.isoformat()


def calculate_win_probability(odds: int) -> float:
    """Calculate win probability from American odds."""
    if odds > 0:
        return 100 / (odds + 100)
    else:
        return abs(odds) / (abs(odds) + 100)


def validate_odds(odds: int) -> bool:
    """Validate that odds are within reasonable range."""
    return -1000 <= odds <= 1000


def format_currency(amount: float) -> str:
    """Format currency for display."""
    return f"${amount:,.2f}"


def safe_json_loads(data: str) -> Any:
    """Safely load JSON data."""
    try:
        return json.loads(data)
    except json.JSONDecodeError:
        return None


def paginate_results(items: List[Any], page: int = 1, page_size: int = 10) -> Dict[str, Any]:
    """Paginate a list of items."""
    start_idx = (page - 1) * page_size
    end_idx = start_idx + page_size
    
    paginated_items = items[start_idx:end_idx]
    
    return {
        "items": paginated_items,
        "page": page,
        "page_size": page_size,
        "total": len(items),
        "total_pages": (len(items) + page_size - 1) // page_size
    }
