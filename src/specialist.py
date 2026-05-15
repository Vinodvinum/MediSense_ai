"""
Specialist recommendation system based on predicted diseases.
"""

from typing import Dict, List, Optional
from pathlib import Path

from src.config import SPECIALISTS_PATH
from src.utils import load_json_file


class SpecialistRecommender:
    """
    Recommends medical specialists based on disease predictions.
    """
    
    def __init__(self, specialists_path: Path = SPECIALISTS_PATH):
        """
        Initialize the specialist recommender.
        
        Args:
            specialists_path: Path to specialists mapping JSON file
        """
        self.specialists_path = specialists_path
        self.specialists_db = self._load_specialists_database()
    
    def _load_specialists_database(self) -> Dict[str, str]:
        """
        Load specialists database from JSON file.
        
        Returns:
            Dictionary mapping diseases to specialists
        """
        try:
            return load_json_file(self.specialists_path)
        except Exception as e:
            print(f"Error loading specialists database: {e}")
            return {}
    
    def get_specialist(self, disease_name: str) -> Optional[str]:
        """
        Get the recommended specialist for a disease.
        
        Args:
            disease_name: Name of the disease
            
        Returns:
            Specialist name or None if not found
        """
        return self.specialists_db.get(disease_name)
    
    def recommend_specialists(self, disease_predictions: List[Dict]) -> Dict[str, int]:
        """
        Recommend specialists based on disease predictions.
        
        Args:
            disease_predictions: List of disease predictions with confidence scores
            
        Returns:
            Dictionary of specialists with recommendation frequency
        """
        specialist_count = {}
        
        for prediction in disease_predictions:
            disease = prediction.get("disease")
            specialist = self.get_specialist(disease)
            
            if specialist:
                specialist_count[specialist] = specialist_count.get(specialist, 0) + 1
        
        return specialist_count
    
    def get_top_specialist(self, disease_predictions: List[Dict]) -> Optional[str]:
        """
        Get the top recommended specialist based on disease predictions.
        
        Args:
            disease_predictions: List of disease predictions
            
        Returns:
            Name of the top specialist or None if no specialists found
        """
        if not disease_predictions:
            return None
        
        # Get specialist from the top prediction
        top_disease = disease_predictions[0].get("disease")
        return self.get_specialist(top_disease)
    
    def get_all_specialists(self) -> List[str]:
        """
        Get list of all specialists in the database.
        
        Returns:
            List of specialist names
        """
        return list(set(self.specialists_db.values()))
    
    def get_diseases_for_specialist(self, specialist: str) -> List[str]:
        """
        Get all diseases treated by a specific specialist.
        
        Args:
            specialist: Specialist name
            
        Returns:
            List of diseases treated by the specialist
        """
        return [
            disease for disease, spec in self.specialists_db.items()
            if spec.lower() == specialist.lower()
        ]
    
    def add_specialist_mapping(self, disease: str, specialist: str) -> None:
        """
        Add a disease-to-specialist mapping.
        
        Args:
            disease: Disease name
            specialist: Specialist name
        """
        self.specialists_db[disease] = specialist
    
    def reload_database(self) -> None:
        """Reload the specialists database from file."""
        self.specialists_db = self._load_specialists_database()
