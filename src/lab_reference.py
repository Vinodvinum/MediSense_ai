"""
Lab Reference Module - Laboratory test reference ranges and interpretation.
"""

import json
from typing import Dict, List, Optional
from pathlib import Path

from src.config import DATA_DIR


class LabReference:
    """Provides laboratory test reference ranges and interpretations."""
    
    def __init__(self):
        """Initialize lab reference with test data from JSON file."""
        self.lab_tests_path = DATA_DIR / "lab_tests.json"
        self.data = self._load_lab_tests()
    
    def _load_lab_tests(self) -> Dict:
        """Load lab tests data from JSON file."""
        try:
            with open(self.lab_tests_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Lab tests file not found at {self.lab_tests_path}")
            return {"lab_tests": {}}
    
    def search_test(self, test_name: str) -> Optional[Dict]:
        """
        Search for a lab test by name.
        
        Args:
            test_name: Name or partial name of the lab test
            
        Returns:
            Test information dictionary or None if not found
        """
        test_key = test_name.lower().replace(" ", "_").replace("(", "").replace(")", "")
        
        for key, data in self.data.get("lab_tests", {}).items():
            if key.lower() == test_key or test_name.lower() in data.get("name", "").lower():
                return data
        
        return None
    
    def get_all_tests(self) -> List[Dict]:
        """Get all available lab tests."""
        return list(self.data.get("lab_tests", {}).values())
    
    def get_test_names(self) -> List[str]:
        """Get names of all available tests."""
        tests = []
        for test_data in self.data.get("lab_tests", {}).values():
            tests.append(test_data.get("name", ""))
        return sorted(tests)
    
    def get_normal_range(self, test_name: str) -> Optional[str]:
        """
        Get the normal range for a specific test.
        
        Args:
            test_name: Name of the lab test
            
        Returns:
            Normal range string or None if not found
        """
        test = self.search_test(test_name)
        
        if test:
            # Check for gender-specific ranges
            if "normal_range_male" in test and "normal_range_female" in test:
                return f"Male: {test['normal_range_male']}, Female: {test['normal_range_female']}"
            elif "normal_range_postprandial" in test:
                return f"Fasting: {test['normal_range']}, Postprandial: {test['normal_range_postprandial']}"
            else:
                return test.get("normal_range", "")
        
        return None
    
    def get_test_interpretation(self, test_name: str, value: float) -> Optional[str]:
        """
        Get interpretation of test result based on value.
        
        Args:
            test_name: Name of the lab test
            value: Result value
            
        Returns:
            Interpretation of the result
        """
        test = self.search_test(test_name)
        
        if not test:
            return None
        
        interpretation = test.get("interpretation", {})
        
        # Parse normal range to get boundaries
        normal_range = test.get("normal_range", "")
        
        if "less than" in normal_range.lower():
            try:
                max_val = float(normal_range.split()[-2])
                if value < max_val:
                    return "Normal"
                else:
                    return "High"
            except:
                pass
        
        if "more than" in normal_range.lower() or "greater than" in normal_range.lower():
            try:
                min_val = float(normal_range.split()[-2])
                if value > min_val:
                    return "Normal"
                else:
                    return "Low"
            except:
                pass
        
        # Try numeric range parsing
        if "-" in normal_range:
            try:
                parts = normal_range.split("-")
                min_val = float(parts[0].split()[-1])
                max_val = float(parts[-1].split()[0])
                
                if min_val <= value <= max_val:
                    return "Normal"
                elif value < min_val:
                    return "Low"
                else:
                    return "High"
            except:
                pass
        
        return "Unable to interpret"
    
    def get_test_preparation(self, test_name: str) -> Optional[str]:
        """
        Get preparation instructions for a test.
        
        Args:
            test_name: Name of the lab test
            
        Returns:
            Preparation instructions or None if not found
        """
        test = self.search_test(test_name)
        
        if test:
            return test.get("preparation", "No special preparation needed")
        
        return None
    
    def get_test_description(self, test_name: str) -> Optional[str]:
        """
        Get description of a test.
        
        Args:
            test_name: Name of the lab test
            
        Returns:
            Test description or None if not found
        """
        test = self.search_test(test_name)
        
        if test:
            return test.get("description", "")
        
        return None
    
    def get_critical_values(self, test_name: str) -> Optional[Dict]:
        """
        Get critical/alert values for a test.
        
        Args:
            test_name: Name of the lab test
            
        Returns:
            Critical values information or None
        """
        test = self.search_test(test_name)
        
        if test and "interpretation" in test:
            interpretation = test.get("interpretation", {})
            return {
                "low": interpretation.get("low", ""),
                "high": interpretation.get("high", "")
            }
        
        return None
