"""
Utility functions for MediSense AI.
"""

import json
from pathlib import Path
from typing import Dict, List, Any, Optional


def load_json_file(file_path: Path) -> Dict[str, Any]:
    """
    Load JSON data from a file.
    
    Args:
        file_path: Path to the JSON file
        
    Returns:
        Dictionary containing the JSON data
        
    Raises:
        FileNotFoundError: If the file doesn't exist
        json.JSONDecodeError: If the JSON is invalid
    """
    if not file_path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    with open(file_path, 'r', encoding='utf-8') as f:
        return json.load(f)


def normalize_symptom(symptom: str) -> str:
    """
    Normalize a symptom string for comparison.
    
    Args:
        symptom: Raw symptom text
        
    Returns:
        Normalized symptom (lowercase, stripped whitespace)
    """
    return symptom.strip().lower()


def calculate_similarity(text1: str, text2: str) -> float:
    """
    Calculate similarity between two text strings (simple approach).
    
    Args:
        text1: First text
        text2: Second text
        
    Returns:
        Similarity score between 0 and 1
    """
    text1_lower = text1.lower()
    text2_lower = text2.lower()
    
    # Simple exact match
    if text1_lower == text2_lower:
        return 1.0
    
    # Check if one contains the other
    if text1_lower in text2_lower or text2_lower in text1_lower:
        return 0.8
    
    # Calculate word-level similarity
    words1 = set(text1_lower.split())
    words2 = set(text2_lower.split())
    
    if not words1 or not words2:
        return 0.0
    
    common_words = words1.intersection(words2)
    return len(common_words) / max(len(words1), len(words2))


def safe_divide(numerator: float, denominator: float, default: float = 0.0) -> float:
    """
    Safely divide two numbers, handling division by zero.
    
    Args:
        numerator: Numerator
        denominator: Denominator
        default: Default value if denominator is zero
        
    Returns:
        Result of division or default value
    """
    return numerator / denominator if denominator > 0 else default


def format_percentage(value: float, decimals: int = 2) -> str:
    """
    Format a value as a percentage string.
    
    Args:
        value: Value between 0 and 100
        decimals: Number of decimal places
        
    Returns:
        Formatted percentage string
    """
    return f"{value:.{decimals}f}%"


def get_severity_color(severity: str) -> str:
    """
    Get color code for severity level.
    
    Args:
        severity: Severity level (mild, moderate, high)
        
    Returns:
        Color code or name
    """
    color_map = {
        "mild": "green",
        "moderate": "orange",
        "high": "red"
    }
    return color_map.get(severity.lower(), "gray")
