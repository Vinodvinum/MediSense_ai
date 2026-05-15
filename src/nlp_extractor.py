"""
NLP Extractor for symptom extraction from user input.
Uses spaCy for basic NLP and supports medical NER models.
"""

import os
import re
from typing import Any, List

try:
    import spacy
    SPACY_AVAILABLE = True
except ImportError:
    SPACY_AVAILABLE = False

try:
    from transformers import pipeline
    TRANSFORMERS_AVAILABLE = True
except ImportError:
    TRANSFORMERS_AVAILABLE = False

from src.config import NLP_MODEL, USE_MEDICAL_NER, MEDICAL_NER_MODEL


class NLPExtractor:
    """
    Extracts medical symptoms from user input text using NLP techniques.
    Supports both basic spaCy models and medical NER models.
    """
    
    def __init__(self, use_medical_model: bool = False):
        """
        Initialize the NLP extractor.
        
        Args:
            use_medical_model: Whether to use a medical NER model
        """
        self.nlp = None
        self.use_medical_model = use_medical_model
        self.backend_name = "keywords"
        self.model_name = NLP_MODEL
        self._load_model()
        
        # Common symptom keywords for fallback extraction
        self.symptom_keywords = {
            "fever", "cough", "headache", "body pain", "fatigue", "chills",
            "sneezing", "runny nose", "sore throat", "loss of taste", "loss of smell",
            "joint pain", "rash", "nausea", "vomiting", "light sensitivity",
            "chest pain", "shortness of breath", "wheezing", "diarrhea", "abdominal pain",
            "dizziness", "blurred vision", "frequent urination", "thirst",
            "unconsciousness", "fainting", "confusion", "severe bleeding",
            "muscle pain", "itchy eyes", "congestion"
        }
    
    def _load_model(self) -> None:
        """Load spaCy model for NLP processing."""
        if not SPACY_AVAILABLE:
            print("Warning: spaCy not installed. Using basic keyword extraction.")
            return
        
        try:
            if self.use_medical_model:
                if self._load_transformer_medical_model():
                    return

                # Try to load a local spaCy medical model as a second option.
                try:
                    self.nlp = spacy.load("en_ner_bc5cdr_md")
                    self.backend_name = "spacy-medical:en_ner_bc5cdr_md"
                    self.model_name = "en_ner_bc5cdr_md"
                    print("Loaded medical NER model: en_ner_bc5cdr_md")
                    return
                except OSError:
                    print("Medical NER model not found. Falling back to en_core_web_sm")
                    self.nlp = spacy.load(NLP_MODEL)
                    self.backend_name = f"spacy:{NLP_MODEL}"
                    self.model_name = NLP_MODEL
            else:
                self.nlp = spacy.load(NLP_MODEL)
                self.backend_name = f"spacy:{NLP_MODEL}"
                self.model_name = NLP_MODEL
                print(f"Loaded NLP model: {NLP_MODEL}")
        except OSError as e:
            print(f"Failed to load spaCy model: {e}")
            print("Downloading model...")
            import subprocess
            import sys
            subprocess.run([sys.executable, "-m", "spacy", "download", NLP_MODEL], check=False)
            try:
                self.nlp = spacy.load(NLP_MODEL)
                self.backend_name = f"spacy:{NLP_MODEL}"
                self.model_name = NLP_MODEL
            except:
                print("Warning: Could not load spaCy model. Using basic extraction.")

    def _load_transformer_medical_model(self) -> bool:
        """Load a real Hugging Face medical NER model when available."""
        if not TRANSFORMERS_AVAILABLE:
            return False

        try:
            self.nlp = pipeline(
                task="token-classification",
                model=MEDICAL_NER_MODEL,
                aggregation_strategy="simple"
            )
            self.backend_name = f"transformers:{MEDICAL_NER_MODEL}"
            self.model_name = MEDICAL_NER_MODEL
            print(f"Loaded medical NER model: {MEDICAL_NER_MODEL}")
            return True
        except Exception as exc:
            print(f"Medical transformer NER unavailable: {exc}")
            return False
    
    def extract_symptoms(self, text: str) -> List[str]:
        """
        Extract symptoms from user input text.
        
        Args:
            text: User input text describing symptoms
            
        Returns:
            List of extracted symptoms
        """
        if not text or not isinstance(text, str):
            return []
        
        text_lower = text.lower()
        
        # First, try NLP-based extraction if model is available
        if self.nlp is not None:
            symptoms = self._extract_with_nlp(text)
            if symptoms:
                return symptoms
        
        # Fallback to keyword-based extraction
        return self._extract_with_keywords(text_lower)
    
    def _extract_with_nlp(self, text: str) -> List[str]:
        """
        Extract symptoms using spaCy NLP model.
        
        Args:
            text: Input text
            
        Returns:
            List of extracted symptoms
        """
        try:
            if self.backend_name.startswith("transformers:"):
                return self._extract_with_transformers(text)

            doc = self.nlp(text)
            symptoms = []
            
            # Extract named entities for medical terms
            for ent in doc.ents:
                if ent.label_ in ["SYMPTOM", "DISEASE", "MEDICATION"]:
                    symptom = ent.text.lower().strip()
                    if symptom and symptom not in symptoms:
                        symptoms.append(symptom)
            
            # If no entities found, use noun chunks as fallback
            if not symptoms:
                for chunk in doc.noun_chunks:
                    noun = chunk.text.lower().strip()
                    if self._is_symptom_like(noun):
                        if noun not in symptoms:
                            symptoms.append(noun)
            
            return symptoms
        except Exception as e:
            print(f"Error in NLP extraction: {e}")
            return []

    def _extract_with_transformers(self, text: str) -> List[str]:
        """Extract symptoms using a Hugging Face token classification pipeline."""
        try:
            entities = self.nlp(text)
            symptoms = []

            accepted_labels = {
                "SYMPTOM",
                "SIGNS",
                "SIGN",
                "DISEASE",
                "CONDITION",
                "DISORDER",
                "PROBLEM",
                "BODYPART",
                "ANATOMY",
                "MEDICAL_CONDITION"
            }

            for entity in entities:
                label = str(entity.get("entity_group") or entity.get("entity") or "").upper()
                value = str(entity.get("word") or entity.get("text") or "").strip()
                normalized = self.preprocess_text(value)

                if not normalized:
                    continue

                if label in accepted_labels or self._is_symptom_like(normalized):
                    if normalized not in symptoms:
                        symptoms.append(normalized)

            return symptoms
        except Exception as e:
            print(f"Error in transformer extraction: {e}")
            return []
    
    def _extract_with_keywords(self, text: str) -> List[str]:
        """
        Extract symptoms using keyword matching (fallback method).
        
        Args:
            text: Input text (lowercase)
            
        Returns:
            List of extracted symptoms
        """
        symptoms = []
        
        for keyword in self.symptom_keywords:
            if keyword in text:
                symptoms.append(keyword)
        
        # Also check for variations with spaces/punctuation
        text_words = re.findall(r'\w+', text.lower())
        for keyword in self.symptom_keywords:
            keyword_words = keyword.split()
            if len(keyword_words) > 1:
                # Check for multi-word symptoms
                phrase_pattern = r'\b' + r'\s+'.join(keyword_words) + r'\b'
                if re.search(phrase_pattern, text):
                    if keyword not in symptoms:
                        symptoms.append(keyword)
        
        return symptoms
    
    def _is_symptom_like(self, text: str) -> bool:
        """
        Check if a text is likely a symptom based on patterns.
        
        Args:
            text: Text to check
            
        Returns:
            True if the text appears to be a symptom
        """
        # Check if it matches known symptoms
        if text in self.symptom_keywords:
            return True
        
        # Check for common symptom patterns
        symptom_patterns = [
            r'pain', r'ache', r'fever', r'sore', r'swelling',
            r'itchy', r'burning', r'fatigue', r'weakness', r'rash'
        ]
        
        for pattern in symptom_patterns:
            if re.search(pattern, text):
                return True
        
        return False
    
    def preprocess_text(self, text: str) -> str:
        """
        Preprocess user input text.
        
        Args:
            text: Raw input text
            
        Returns:
            Preprocessed text
        """
        # Remove extra whitespace
        text = re.sub(r'\s+', ' ', text).strip()
        # Convert to lowercase
        text = text.lower()
        return text
    
    def get_symptom_suggestions(self, partial_symptom: str) -> List[str]:
        """
        Get symptom suggestions based on partial input.
        
        Args:
            partial_symptom: Partial symptom text
            
        Returns:
            List of matching symptoms
        """
        partial_lower = partial_symptom.lower().strip()
        return [s for s in self.symptom_keywords if s.startswith(partial_lower)]
