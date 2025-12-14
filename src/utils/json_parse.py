"""Utilities for parsing and validating JSON responses."""
import json
from typing import Dict, Any, Optional


def parse_json_safe(text: str) -> Optional[Dict[str, Any]]:
    """
    Safely parse JSON from text, handling markdown code blocks.
    
    Args:
        text: Text that may contain JSON
        
    Returns:
        Parsed JSON dictionary or None if parsing fails
    """
    if not text:
        return None
    
    cleaned = text.strip()
    
    # Remove markdown code blocks
    if cleaned.startswith("```json"):
        cleaned = cleaned[7:]
    elif cleaned.startswith("```"):
        cleaned = cleaned[3:]
    
    if cleaned.endswith("```"):
        cleaned = cleaned[:-3]
    
    cleaned = cleaned.strip()
    
    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        return None


def extract_json_field(data: Dict[str, Any], field: str, default: Any = None) -> Any:
    """
    Safely extract a field from a JSON dictionary.
    
    Args:
        data: JSON dictionary
        field: Field name to extract
        default: Default value if field doesn't exist
        
    Returns:
        Field value or default
    """
    return data.get(field, default) if isinstance(data, dict) else default

