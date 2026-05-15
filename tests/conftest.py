"""
Pytest configuration and fixtures.
"""

import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

import pytest


@pytest.fixture(scope="session")
def test_data():
    """Provide test data for the entire test session."""
    return {
        "symptoms_single": ["fever"],
        "symptoms_multiple": ["fever", "cough", "headache"],
        "symptoms_empty": [],
        "diseases": ["Flu", "COVID-19", "Common Cold"]
    }
