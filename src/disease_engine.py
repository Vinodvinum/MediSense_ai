"""
Disease prediction engine for symptom-to-disease matching.
"""

from typing import Dict, List, Tuple, Any
from pathlib import Path
import json

from src.config import DISEASE_DB_PATH, MIN_CONFIDENCE_THRESHOLD, TOP_DISEASES_COUNT
from src.symptom_catalog import canonicalize_symptom
from src.utils import calculate_similarity, load_json_file, safe_divide


class DiseaseEngine:
    """
    Predicts diseases based on extracted symptoms.
    Uses confidence scoring based on symptom overlap.
    """
    
    def __init__(self, disease_db_path: Path = DISEASE_DB_PATH):
        """
        Initialize the disease engine.
        
        Args:
            disease_db_path: Path to disease database JSON file
        """
        self.disease_db_path = disease_db_path
        self.disease_db = self._load_disease_database()
    
    def _load_disease_database(self) -> Dict[str, Any]:
        """
        Load disease database from JSON file.
        
        Returns:
            Dictionary containing disease information
        """
        try:
            return load_json_file(self.disease_db_path)
        except Exception as e:
            print(f"Error loading disease database: {e}")
            return {}
    
    def predict_diseases(self, symptoms: List[str], top_n: int = TOP_DISEASES_COUNT) -> List[Dict[str, Any]]:
        """
        Predict diseases based on symptoms with confidence scores.
        
        Args:
            symptoms: List of extracted symptoms
            top_n: Number of top diseases to return
            
        Returns:
            List of disease predictions sorted by confidence score
        """
        if not symptoms or not self.disease_db:
            return []
        
        # Normalize symptoms and aliases like dyspnea -> shortness of breath.
        symptoms_lower = [canonicalize_symptom(s) for s in symptoms if canonicalize_symptom(s)]
        
        # Calculate confidence scores for each disease
        scores = {}
        for disease, disease_info in self.disease_db.items():
            disease_symptoms = disease_info.get("symptoms", [])
            if not disease_symptoms:
                continue
            
            matched_terms = []
            for disease_symptom in disease_symptoms:
                if any(self._symptom_matches(symptom, disease_symptom) for symptom in symptoms_lower):
                    matched_terms.append(disease_symptom)
            
            # Calculate confidence score
            confidence = safe_divide(len(matched_terms), len(disease_symptoms)) * 100
            
            if confidence >= MIN_CONFIDENCE_THRESHOLD:
                scores[disease] = {
                    "confidence": round(confidence, 2),
                    "matched_symptoms": len(matched_terms),
                    "total_symptoms": len(disease_symptoms),
                    "severity": disease_info.get("severity", "unknown"),
                    "matched_terms": matched_terms
                }
        
        # Sort by confidence score (descending)
        sorted_diseases = sorted(
            scores.items(),
            key=lambda x: x[1]["confidence"],
            reverse=True
        )
        
        # Format results
        results = []
        for disease, score_info in sorted_diseases[:top_n]:
            results.append({
                "disease": disease,
                "confidence": score_info["confidence"],
                "matched_symptoms": score_info["matched_symptoms"],
                "total_symptoms": score_info["total_symptoms"],
                "severity": score_info["severity"],
                "matched_terms": score_info["matched_terms"]
            })
        
        return results

    def _symptom_matches(self, user_symptom: str, disease_symptom: str) -> bool:
        """Match exact symptoms, aliases, and close symptom phrases."""
        user_normalized = canonicalize_symptom(user_symptom)
        disease_normalized = canonicalize_symptom(disease_symptom)

        if not user_normalized or not disease_normalized:
            return False

        if user_normalized == disease_normalized:
            return True

        if user_normalized in disease_normalized or disease_normalized in user_normalized:
            return True

        return calculate_similarity(user_normalized, disease_normalized) >= 0.5
    
    def get_disease_info(self, disease_name: str) -> Dict[str, Any]:
        """
        Get detailed information about a disease.
        
        Args:
            disease_name: Name of the disease
            
        Returns:
            Disease information dictionary
        """
        if disease_name in self.disease_db:
            return self.disease_db[disease_name]
        return {}
    
    def get_all_disease_symptoms(self, disease_name: str) -> List[str]:
        """
        Get all symptoms for a specific disease.
        
        Args:
            disease_name: Name of the disease
            
        Returns:
            List of symptoms for the disease
        """
        disease_info = self.get_disease_info(disease_name)
        return disease_info.get("symptoms", [])
    
    def calculate_advanced_score(
        self,
        symptoms: List[str],
        disease_symptoms: List[str],
        boost_factor: float = 1.0
    ) -> float:
        """
        Calculate an advanced confidence score with optional boosting.
        
        Args:
            symptoms: User's symptoms
            disease_symptoms: Disease's known symptoms
            boost_factor: Factor to boost specific diseases
            
        Returns:
            Confidence score (0-100)
        """
        if not disease_symptoms:
            return 0.0
        
        symptoms_lower = [canonicalize_symptom(s) for s in symptoms]
        disease_symptoms_lower = [canonicalize_symptom(s) for s in disease_symptoms]
        
        # Count exact matches
        exact_matches = sum(
            1 for s in symptoms_lower
            if any(self._symptom_matches(s, disease_symptom) for disease_symptom in disease_symptoms_lower)
        )
        
        # Count partial matches (symptom words contained in disease symptoms)
        partial_matches = sum(
            1 for s in symptoms_lower
            if any(s in ds or ds in s for ds in disease_symptoms_lower)
        ) - exact_matches
        partial_matches = max(0, partial_matches)
        
        # Weighted scoring
        score = (exact_matches * 1.0 + partial_matches * 0.5) / len(disease_symptoms)
        score = (score * 100) * boost_factor
        
        return round(min(100, max(0, score)), 2)
    
    def reload_database(self) -> None:
        """Reload the disease database from file."""
        self.disease_db = self._load_disease_database()
    
    def get_disease_count(self) -> int:
        """Get total number of diseases in the database."""
        return len(self.disease_db)
    
    def get_all_diseases(self) -> List[str]:
        """Get list of all diseases in the database."""
        return list(self.disease_db.keys())
