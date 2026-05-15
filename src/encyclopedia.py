"""
Medical Encyclopedia Module - Searchable healthcare knowledge base.
"""

import json
from typing import Dict, List, Optional
from pathlib import Path

from src.config import DATA_DIR


class MedicalEncyclopedia:
    """Provides searchable medical information and knowledge base."""
    
    def __init__(self):
        """Initialize the encyclopedia with data from JSON file."""
        self.encyclopedia_path = DATA_DIR / "encyclopedia.json"
        self.data = self._load_encyclopedia()
    
    def _load_encyclopedia(self) -> Dict:
        """Load encyclopedia data from JSON file."""
        try:
            with open(self.encyclopedia_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Encyclopedia file not found at {self.encyclopedia_path}")
            return {"diseases": {}, "symptoms": {}, "medications": {}}
    
    def search_disease(self, disease_name: str) -> Optional[Dict]:
        """
        Search for disease information by name.
        
        Args:
            disease_name: Name or partial name of the disease
            
        Returns:
            Disease information dictionary or None if not found
        """
        disease_key = disease_name.lower().replace(" ", "_").replace("-", "_")
        
        for key, data in self.data.get("diseases", {}).items():
            if key.lower() == disease_key or disease_name.lower() in data.get("name", "").lower():
                return data
        
        return None
    
    def search_symptom(self, symptom_name: str) -> Optional[Dict]:
        """
        Search for symptom information by name.
        
        Args:
            symptom_name: Name of the symptom
            
        Returns:
            Symptom information dictionary or None if not found
        """
        symptom_key = symptom_name.lower()
        
        for key, data in self.data.get("symptoms", {}).items():
            if key.lower() == symptom_key:
                return data
        
        return None
    
    def search_medication(self, medication_name: str) -> Optional[Dict]:
        """
        Search for medication information by name.
        
        Args:
            medication_name: Name of the medication
            
        Returns:
            Medication information dictionary or None if not found
        """
        med_key = medication_name.lower()
        
        for key, data in self.data.get("medications", {}).items():
            if key.lower() == med_key or medication_name.lower() in data.get("name", "").lower():
                return data
        
        return None
    
    def get_first_aid(self, condition: str) -> Optional[Dict]:
        """
        Get first aid information for a condition.
        
        Args:
            condition: Medical condition
            
        Returns:
            First aid information or None if not found
        """
        condition_key = condition.lower()
        
        for key, data in self.data.get("first_aid", {}).items():
            if key.lower() == condition_key:
                return data
        
        return None
    
    def get_preventive_care(self) -> Dict:
        """
        Get preventive care recommendations.
        
        Returns:
            Dictionary of preventive care tips
        """
        return self.data.get("preventive_care", {})
    
    def get_all_diseases(self) -> List[str]:
        """Get list of all available diseases."""
        return list(self.data.get("diseases", {}).keys())
    
    def get_all_symptoms(self) -> List[str]:
        """Get list of all available symptoms."""
        return list(self.data.get("symptoms", {}).keys())
    
    def get_all_medications(self) -> List[str]:
        """Get list of all available medications."""
        return list(self.data.get("medications", {}).keys())
    
    def get_disease_by_symptom(self, symptom: str) -> List[str]:
        """
        Get diseases that have a specific symptom.
        
        Args:
            symptom: Symptom name
            
        Returns:
            List of disease names
        """
        symptom_lower = symptom.lower()
        diseases = []
        
        for disease_key, disease_data in self.data.get("diseases", {}).items():
            if any(symptom_lower in s.lower() for s in disease_data.get("symptoms", [])):
                diseases.append(disease_data.get("name", disease_key))
        
        return diseases
