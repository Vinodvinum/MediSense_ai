"""
Emergency symptom detector for critical conditions.
"""

from typing import List, Dict, Tuple, Optional
from src.config import EMERGENCY_SYMPTOMS


class EmergencyDetector:
    """
    Detects emergency symptoms that require immediate medical attention.
    """
    
    def __init__(self, emergency_symptoms: set = None):
        """
        Initialize the emergency detector.
        
        Args:
            emergency_symptoms: Set of emergency symptom keywords (uses config default if None)
        """
        self.emergency_symptoms = emergency_symptoms or EMERGENCY_SYMPTOMS
    
    def is_emergency(self, symptoms: List[str]) -> bool:
        """
        Check if any emergency symptoms are present.
        
        Args:
            symptoms: List of symptoms to check
            
        Returns:
            True if emergency symptoms are detected
        """
        if not symptoms:
            return False
        
        symptoms_lower = [s.lower().strip() for s in symptoms]
        
        for emergency_symptom in self.emergency_symptoms:
            for user_symptom in symptoms_lower:
                if emergency_symptom in user_symptom or user_symptom in emergency_symptom:
                    return True
        
        return False
    
    def get_emergency_symptoms(self, symptoms: List[str]) -> List[str]:
        """
        Get list of detected emergency symptoms.
        
        Args:
            symptoms: List of symptoms to check
            
        Returns:
            List of emergency symptoms found
        """
        detected_emergency = []
        symptoms_lower = [s.lower().strip() for s in symptoms]
        
        for emergency_symptom in self.emergency_symptoms:
            for user_symptom in symptoms_lower:
                if emergency_symptom in user_symptom or user_symptom in emergency_symptom:
                    if emergency_symptom not in detected_emergency:
                        detected_emergency.append(emergency_symptom)
        
        return detected_emergency
    
    def get_emergency_level(self, symptoms: List[str]) -> str:
        """
        Determine the emergency level based on symptoms.
        
        Args:
            symptoms: List of symptoms to assess
            
        Returns:
            Emergency level: 'none', 'moderate', 'severe'
        """
        emergency_symptoms_found = self.get_emergency_symptoms(symptoms)
        
        if not emergency_symptoms_found:
            return "none"
        
        # Define severe emergency symptoms
        severe_emergency = {
            "chest pain",
            "shortness of breath",
            "unconsciousness",
            "fainting",
            "severe bleeding",
            "difficulty breathing",
            "respiratory distress",
            "blue lips",
            "sudden paralysis",
            "weakness on one side",
            "slurred speech",
            "seizure",
            "anaphylaxis",
            "suicidal thoughts"
        }
        
        # Check if any severe symptoms are present
        for symptom in emergency_symptoms_found:
            if symptom in severe_emergency:
                return "severe"
        
        return "moderate"
    
    def get_emergency_message(self, symptoms: List[str]) -> Optional[str]:
        """
        Get appropriate emergency message based on symptoms.
        
        Args:
            symptoms: List of symptoms
            
        Returns:
            Emergency message or None if not emergency
        """
        level = self.get_emergency_level(symptoms)
        
        if level == "none":
            return None
        
        emergency_symp = self.get_emergency_symptoms(symptoms)
        
        if level == "severe":
            return f"**Severe emergency alert:** Detected critical symptoms ({', '.join(emergency_symp[:2])}). Seek immediate medical attention and call your local emergency number."
        else:
            return f"**Urgent care alert:** Detected emergency symptoms ({', '.join(emergency_symp[:2])}). Please seek medical attention soon."
    
    def get_guidance(self, symptoms: List[str]) -> str:
        """
        Get emergency guidance based on symptom severity.
        
        Args:
            symptoms: List of symptoms
            
        Returns:
            Guidance message
        """
        level = self.get_emergency_level(symptoms)
        
        if level == "severe":
            return "Call emergency services (911 or local equivalent) immediately. Do not delay."
        elif level == "moderate":
            return "Visit an emergency room or urgent care center as soon as possible."
        else:
            return "Schedule an appointment with a healthcare provider."
    
    def add_emergency_symptom(self, symptom: str) -> None:
        """
        Add a new emergency symptom to the detector.
        
        Args:
            symptom: Symptom to add as emergency
        """
        self.emergency_symptoms.add(symptom.lower().strip())
    
    def remove_emergency_symptom(self, symptom: str) -> None:
        """
        Remove an emergency symptom from the detector.
        
        Args:
            symptom: Symptom to remove
        """
        self.emergency_symptoms.discard(symptom.lower().strip())
    
    def get_all_emergency_symptoms(self) -> List[str]:
        """
        Get list of all emergency symptoms.
        
        Returns:
            List of all emergency symptoms
        """
        return sorted(list(self.emergency_symptoms))
