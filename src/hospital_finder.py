"""
Hospital Finder Module - Search hospitals in Mysuru by specialty.
"""

import json
from typing import Dict, List, Optional
from pathlib import Path

from src.config import DATA_DIR


class HospitalFinder:
    """Finds and recommends hospitals in Mysuru area by specialty."""
    
    def __init__(self):
        """Initialize hospital finder with Mysuru hospital data."""
        self.hospitals_path = DATA_DIR / "hospitals.json"
        self.data = self._load_hospitals()
    
    def _load_hospitals(self) -> Dict:
        """Load hospital data from JSON file."""
        try:
            with open(self.hospitals_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except FileNotFoundError:
            print(f"Hospitals file not found at {self.hospitals_path}")
            return {"hospitals": {}, "specialties": []}
    
    def search_by_specialty(self, specialty: str) -> List[Dict]:
        """
        Search hospitals by medical specialty.
        
        Args:
            specialty: Medical specialty name (e.g., "Cardiology")
            
        Returns:
            List of hospitals offering that specialty
        """
        matching_hospitals = []
        specialty_lower = specialty.lower()
        
        for hospital_key, hospital_data in self.data.get("hospitals", {}).items():
            specialties = [s.lower() for s in hospital_data.get("specialties", [])]
            if any(specialty_lower in s for s in specialties):
                matching_hospitals.append(hospital_data)
        
        return matching_hospitals
    
    def search_by_category(self, category: str) -> List[Dict]:
        """
        Search hospitals by category (Government or Private).
        
        Args:
            category: "Government" or "Private"
            
        Returns:
            List of hospitals in that category
        """
        matching_hospitals = []
        category_lower = category.lower()
        
        for hospital_key, hospital_data in self.data.get("hospitals", {}).items():
            if hospital_data.get("category", "").lower() == category_lower:
                matching_hospitals.append(hospital_data)
        
        return matching_hospitals
    
    def get_all_hospitals(self) -> List[Dict]:
        """Get all hospitals in Mysuru."""
        return list(self.data.get("hospitals", {}).values())
    
    def get_all_specialties(self) -> List[str]:
        """Get list of all available specialties."""
        return self.data.get("specialties", [])
    
    def get_hospital_by_name(self, hospital_name: str) -> Optional[Dict]:
        """
        Get detailed information about a specific hospital.
        
        Args:
            hospital_name: Name of the hospital
            
        Returns:
            Hospital information or None if not found
        """
        for hospital_key, hospital_data in self.data.get("hospitals", {}).items():
            if hospital_name.lower() in hospital_data.get("name", "").lower():
                return hospital_data
        
        return None
    
    def get_emergency_hospitals(self) -> List[Dict]:
        """Get hospitals with emergency services."""
        emergency_hospitals = []
        
        for hospital_key, hospital_data in self.data.get("hospitals", {}).items():
            if hospital_data.get("emergency_available", False):
                emergency_hospitals.append(hospital_data)
        
        return emergency_hospitals
    
    def get_hospital_contact(self, hospital_name: str) -> Optional[Dict]:
        """
        Get contact information for a hospital.
        
        Args:
            hospital_name: Name of the hospital
            
        Returns:
            Contact information dictionary
        """
        hospital = self.get_hospital_by_name(hospital_name)
        
        if hospital:
            return {
                "name": hospital.get("name"),
                "phone": hospital.get("phone"),
                "address": hospital.get("address"),
                "website": hospital.get("website")
            }
        
        return None
    
    def get_hospitals_by_beds(self, min_beds: int = 0) -> List[Dict]:
        """
        Get hospitals with a minimum number of beds.
        
        Args:
            min_beds: Minimum number of beds required
            
        Returns:
            List of hospitals meeting the criteria
        """
        hospitals = []
        
        for hospital_key, hospital_data in self.data.get("hospitals", {}).items():
            if hospital_data.get("beds", 0) >= min_beds:
                hospitals.append(hospital_data)
        
        return sorted(hospitals, key=lambda x: x.get("beds", 0), reverse=True)
    
    def get_hospitals_with_icu(self) -> List[Dict]:
        """Get hospitals with ICU facilities."""
        icu_hospitals = []
        
        for hospital_key, hospital_data in self.data.get("hospitals", {}).items():
            if hospital_data.get("icu_beds", 0) > 0:
                icu_hospitals.append(hospital_data)
        
        return sorted(icu_hospitals, key=lambda x: x.get("icu_beds", 0), reverse=True)
