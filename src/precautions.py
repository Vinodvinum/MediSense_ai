"""
Precautions and care recommendations for diseases.
"""

from typing import Dict, List, Optional
from pathlib import Path

from src.config import PRECAUTIONS_PATH
from src.utils import load_json_file


class PrecautionsManager:
    """
    Manages precautions and care recommendations for diseases.
    """
    
    def __init__(self, precautions_path: Path = PRECAUTIONS_PATH):
        """
        Initialize the precautions manager.
        
        Args:
            precautions_path: Path to precautions mapping JSON file
        """
        self.precautions_path = precautions_path
        self.precautions_db = self._load_precautions_database()
    
    def _load_precautions_database(self) -> Dict[str, List[str]]:
        """
        Load precautions database from JSON file.
        
        Returns:
            Dictionary mapping diseases to precautions list
        """
        try:
            return load_json_file(self.precautions_path)
        except Exception as e:
            print(f"Error loading precautions database: {e}")
            return {}
    
    def get_precautions(self, disease_name: str) -> List[str]:
        """
        Get precautions for a specific disease.
        
        Args:
            disease_name: Name of the disease
            
        Returns:
            List of precautions for the disease
        """
        return self.precautions_db.get(disease_name, [])
    
    def get_combined_precautions(self, disease_predictions: List[Dict]) -> List[str]:
        """
        Get combined precautions from multiple disease predictions.
        Removes duplicates while preserving order.
        
        Args:
            disease_predictions: List of disease predictions
            
        Returns:
            Combined list of precautions
        """
        combined = []
        seen = set()
        
        for prediction in disease_predictions:
            disease = prediction.get("disease")
            precautions = self.get_precautions(disease)
            
            for precaution in precautions:
                precaution_lower = precaution.lower()
                if precaution_lower not in seen:
                    combined.append(precaution)
                    seen.add(precaution_lower)
        
        return combined
    
    def get_priority_precautions(self, disease_predictions: List[Dict], top_n: int = 5) -> List[str]:
        """
        Get top priority precautions from disease predictions.
        Prioritizes based on disease confidence scores.
        
        Args:
            disease_predictions: List of disease predictions
            top_n: Number of precautions to return
            
        Returns:
            List of top priority precautions
        """
        precautions_score = {}
        
        for i, prediction in enumerate(disease_predictions):
            disease = prediction.get("disease")
            confidence = prediction.get("confidence", 0)
            precautions = self.get_precautions(disease)
            
            for precaution in precautions:
                if precaution not in precautions_score:
                    precautions_score[precaution] = 0
                # Score based on disease rank and confidence
                precautions_score[precaution] += (100 - i * 10) * (confidence / 100)
        
        # Sort by score and get top N
        sorted_precautions = sorted(
            precautions_score.items(),
            key=lambda x: x[1],
            reverse=True
        )
        
        return [p[0] for p in sorted_precautions[:top_n]]
    
    def add_precaution(self, disease: str, precaution: str) -> None:
        """
        Add a precaution for a disease.
        
        Args:
            disease: Disease name
            precaution: Precaution text
        """
        if disease not in self.precautions_db:
            self.precautions_db[disease] = []
        
        if precaution not in self.precautions_db[disease]:
            self.precautions_db[disease].append(precaution)
    
    def remove_precaution(self, disease: str, precaution: str) -> None:
        """
        Remove a precaution for a disease.
        
        Args:
            disease: Disease name
            precaution: Precaution text to remove
        """
        if disease in self.precautions_db:
            try:
                self.precautions_db[disease].remove(precaution)
            except ValueError:
                pass
    
    def get_all_diseases(self) -> List[str]:
        """
        Get list of all diseases with precautions.
        
        Returns:
            List of disease names
        """
        return list(self.precautions_db.keys())
    
    def reload_database(self) -> None:
        """Reload the precautions database from file."""
        self.precautions_db = self._load_precautions_database()
