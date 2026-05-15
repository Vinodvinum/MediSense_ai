"""
Nutrition Module - Dietary recommendations for various health conditions.
"""

import json
from typing import Dict, List, Optional
from pathlib import Path

from src.config import DATA_DIR


class NutritionGuide:
    """Provides nutrition and diet recommendations for various conditions."""
    
    def __init__(self):
        """Initialize nutrition guide with dietary data from JSON file."""
        self.nutrition_path = DATA_DIR / "nutrition.json"
        self.data = self._load_nutrition()
    
    def _load_nutrition(self) -> Dict:
        """Load nutrition data from JSON file."""
        try:
            with open(self.nutrition_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Nutrition file not found at {self.nutrition_path}")
            return {"nutrition": {}}
    
    def get_nutrition_for_condition(self, condition: str) -> Optional[Dict]:
        """
        Get nutrition recommendations for a specific condition.
        
        Args:
            condition: Health condition name
            
        Returns:
            Nutrition information dictionary or None if not found
        """
        condition_key = condition.lower().replace(" ", "_").replace("-", "_")
        
        for key, data in self.data.get("nutrition", {}).items():
            if key.lower() == condition_key or condition.lower() in data.get("name", "").lower():
                return data
        
        return None
    
    def get_foods_to_eat(self, condition: str) -> Optional[List[str]]:
        """
        Get list of recommended foods for a condition.
        
        Args:
            condition: Health condition name
            
        Returns:
            List of foods to eat or None if not found
        """
        nutrition = self.get_nutrition_for_condition(condition)
        
        if nutrition:
            return nutrition.get("foods_to_eat", [])
        
        return None
    
    def get_foods_to_avoid(self, condition: str) -> Optional[List[str]]:
        """
        Get list of foods to avoid for a condition.
        
        Args:
            condition: Health condition name
            
        Returns:
            List of foods to avoid or None if not found
        """
        nutrition = self.get_nutrition_for_condition(condition)
        
        if nutrition:
            return nutrition.get("foods_to_avoid", [])
        
        return None
    
    def get_meal_plan_tips(self, condition: str) -> Optional[List[str]]:
        """
        Get meal planning tips for a condition.
        
        Args:
            condition: Health condition name
            
        Returns:
            List of meal plan tips or None if not found
        """
        nutrition = self.get_nutrition_for_condition(condition)
        
        if nutrition:
            return nutrition.get("meal_plan_tips", [])
        
        return None
    
    def get_all_conditions(self) -> List[str]:
        """Get list of all available conditions."""
        conditions = []
        for condition_data in self.data.get("nutrition", {}).values():
            conditions.append(condition_data.get("name", ""))
        return sorted(conditions)
    
    def get_condition_description(self, condition: str) -> Optional[str]:
        """
        Get description of nutritional needs for a condition.
        
        Args:
            condition: Health condition name
            
        Returns:
            Description or None if not found
        """
        nutrition = self.get_nutrition_for_condition(condition)
        
        if nutrition:
            return nutrition.get("description", "")
        
        return None
    
    def compare_conditions(self, condition1: str, condition2: str) -> Optional[Dict]:
        """
        Compare nutrition recommendations between two conditions.
        
        Args:
            condition1: First health condition name
            condition2: Second health condition name
            
        Returns:
            Dictionary comparing the conditions or None
        """
        nutrition1 = self.get_nutrition_for_condition(condition1)
        nutrition2 = self.get_nutrition_for_condition(condition2)
        
        if nutrition1 and nutrition2:
            return {
                "condition1": {
                    "name": nutrition1.get("name"),
                    "foods_to_eat": nutrition1.get("foods_to_eat", []),
                    "foods_to_avoid": nutrition1.get("foods_to_avoid", [])
                },
                "condition2": {
                    "name": nutrition2.get("name"),
                    "foods_to_eat": nutrition2.get("foods_to_eat", []),
                    "foods_to_avoid": nutrition2.get("foods_to_avoid", [])
                },
                "foods_recommended_for_both": list(
                    set(nutrition1.get("foods_to_eat", [])) & 
                    set(nutrition2.get("foods_to_eat", []))
                ),
                "foods_to_avoid_in_both": list(
                    set(nutrition1.get("foods_to_avoid", [])) & 
                    set(nutrition2.get("foods_to_avoid", []))
                )
            }
        
        return None
    
    def get_quick_tips(self, condition: str) -> Optional[str]:
        """
        Get quick summary tips for a condition.
        
        Args:
            condition: Health condition name
            
        Returns:
            Summary tips string or None
        """
        tips = self.get_meal_plan_tips(condition)
        
        if tips:
            return " | ".join(tips[:3])  # Return first 3 tips
        
        return None
