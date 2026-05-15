"""
Unit tests for NLP Extractor module.
"""

import pytest
from src.nlp_extractor import NLPExtractor


@pytest.fixture
def nlp_extractor():
    """Create an NLP extractor instance for testing."""
    return NLPExtractor(use_medical_model=False)


def test_extract_symptoms_basic(nlp_extractor):
    """Test basic symptom extraction."""
    text = "I have fever and headache"
    symptoms = nlp_extractor.extract_symptoms(text)
    
    assert len(symptoms) > 0
    assert any("fever" in s.lower() for s in symptoms)
    assert any("headache" in s.lower() for s in symptoms)


def test_extract_symptoms_multiple(nlp_extractor):
    """Test extraction of multiple symptoms."""
    text = "I have fever, cough, sore throat, and body pain"
    symptoms = nlp_extractor.extract_symptoms(text)
    
    assert len(symptoms) >= 3
    assert any("fever" in s.lower() for s in symptoms)
    assert any("cough" in s.lower() for s in symptoms)


def test_extract_symptoms_empty(nlp_extractor):
    """Test with empty input."""
    text = ""
    symptoms = nlp_extractor.extract_symptoms(text)
    
    assert len(symptoms) == 0


def test_extract_symptoms_none(nlp_extractor):
    """Test with None input."""
    symptoms = nlp_extractor.extract_symptoms(None)
    
    assert len(symptoms) == 0


def test_preprocess_text(nlp_extractor):
    """Test text preprocessing."""
    text = "  I  have   FEVER  AND   headache  "
    processed = nlp_extractor.preprocess_text(text)
    
    assert processed == "i have fever and headache"
    assert "  " not in processed  # No double spaces


def test_symptom_suggestions(nlp_extractor):
    """Test symptom suggestions based on partial input."""
    suggestions = nlp_extractor.get_symptom_suggestions("fe")
    
    assert len(suggestions) > 0
    assert "fever" in suggestions


def test_symptom_keywords_populated(nlp_extractor):
    """Test that symptom keywords are populated."""
    assert len(nlp_extractor.symptom_keywords) > 0
    assert "fever" in nlp_extractor.symptom_keywords
    assert "cough" in nlp_extractor.symptom_keywords


def test_is_symptom_like(nlp_extractor):
    """Test symptom pattern recognition."""
    assert nlp_extractor._is_symptom_like("headache") is True
    assert nlp_extractor._is_symptom_like("chest pain") is True
    assert nlp_extractor._is_symptom_like("fever") is True
    assert nlp_extractor._is_symptom_like("random text") is False


def test_extract_symptoms_with_special_chars(nlp_extractor):
    """Test symptom extraction with special characters."""
    text = "I have: fever; cough, and headache!"
    symptoms = nlp_extractor.extract_symptoms(text)
    
    assert len(symptoms) > 0


def test_extract_symptoms_case_insensitive(nlp_extractor):
    """Test that extraction is case-insensitive."""
    text1 = "I have fever and headache"
    text2 = "I have FEVER and HEADACHE"
    
    symptoms1 = set(s.lower() for s in nlp_extractor.extract_symptoms(text1))
    symptoms2 = set(s.lower() for s in nlp_extractor.extract_symptoms(text2))
    
    assert symptoms1 == symptoms2


def test_extract_medical_aliases(nlp_extractor):
    """Test extraction of medical terminology aliases."""
    text = "Patient reports hyperpyrexia, dyspnea, and myalgia."
    symptoms = nlp_extractor.extract_symptoms(text)

    assert "high fever" in symptoms
    assert "shortness of breath" in symptoms
    assert "muscle pain" in symptoms


def test_extract_numeric_high_fever(nlp_extractor):
    """Test high fever detection from temperature values."""
    symptoms = nlp_extractor.extract_symptoms("My temperature is 103 F with chills.")

    assert "high fever" in symptoms
    assert "chills" in symptoms


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
