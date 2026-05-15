"""
Unit tests for Disease Engine module.
"""

import pytest
from src.disease_engine import DiseaseEngine


@pytest.fixture
def disease_engine():
    """Create a disease engine instance for testing."""
    return DiseaseEngine()


def test_disease_database_loaded(disease_engine):
    """Test that disease database is loaded correctly."""
    assert len(disease_engine.disease_db) > 0


def test_get_disease_info(disease_engine):
    """Test retrieving disease information."""
    if "Flu" in disease_engine.disease_db:
        info = disease_engine.get_disease_info("Flu")
        assert "symptoms" in info
        assert "severity" in info


def test_get_all_disease_symptoms(disease_engine):
    """Test retrieving all symptoms for a disease."""
    if "Flu" in disease_engine.disease_db:
        symptoms = disease_engine.get_all_disease_symptoms("Flu")
        assert len(symptoms) > 0
        assert isinstance(symptoms, list)


def test_predict_diseases_single_symptom(disease_engine):
    """Test disease prediction with a single symptom."""
    symptoms = ["fever"]
    predictions = disease_engine.predict_diseases(symptoms)
    
    assert len(predictions) > 0
    assert predictions[0]["confidence"] > 0


def test_predict_diseases_multiple_symptoms(disease_engine):
    """Test disease prediction with multiple symptoms."""
    symptoms = ["fever", "cough", "headache"]
    predictions = disease_engine.predict_diseases(symptoms)
    
    assert len(predictions) > 0
    # Higher confidence expected with more matching symptoms
    assert predictions[0]["confidence"] >= 0


def test_predict_diseases_empty(disease_engine):
    """Test prediction with empty symptoms list."""
    predictions = disease_engine.predict_diseases([])
    
    assert len(predictions) == 0


def test_predict_diseases_top_n(disease_engine):
    """Test that top_n parameter limits results."""
    symptoms = ["fever", "cough", "headache", "body pain"]
    predictions = disease_engine.predict_diseases(symptoms, top_n=3)
    
    assert len(predictions) <= 3


def test_predict_diseases_sorted_by_confidence(disease_engine):
    """Test that predictions are sorted by confidence."""
    symptoms = ["fever", "cough", "headache"]
    predictions = disease_engine.predict_diseases(symptoms)
    
    if len(predictions) > 1:
        for i in range(len(predictions) - 1):
            assert predictions[i]["confidence"] >= predictions[i + 1]["confidence"]


def test_calculate_advanced_score(disease_engine):
    """Test advanced scoring calculation."""
    user_symptoms = ["fever", "cough"]
    disease_symptoms = ["fever", "cough", "headache"]
    
    score = disease_engine.calculate_advanced_score(user_symptoms, disease_symptoms)
    
    assert 0 <= score <= 100
    assert score > 0  # Should have some score for matching symptoms


def test_calculate_advanced_score_no_match(disease_engine):
    """Test advanced scoring with no matching symptoms."""
    user_symptoms = ["xyz"]
    disease_symptoms = ["fever", "cough"]
    
    score = disease_engine.calculate_advanced_score(user_symptoms, disease_symptoms)
    
    assert score >= 0


def test_disease_count(disease_engine):
    """Test getting disease count."""
    count = disease_engine.get_disease_count()
    
    assert count > 0


def test_get_all_diseases(disease_engine):
    """Test retrieving all diseases."""
    diseases = disease_engine.get_all_diseases()
    
    assert len(diseases) > 0
    assert isinstance(diseases, list)


def test_matched_symptoms_accuracy(disease_engine):
    """Test that matched symptoms are counted correctly."""
    symptoms = ["fever", "cough"]
    predictions = disease_engine.predict_diseases(symptoms)
    
    if predictions:
        # First prediction should have matched_symptoms <= total_symptoms
        assert predictions[0]["matched_symptoms"] <= predictions[0]["total_symptoms"]


def test_predict_diseases_case_insensitive(disease_engine):
    """Test that disease prediction is case-insensitive."""
    symptoms1 = ["fever", "cough"]
    symptoms2 = ["FEVER", "COUGH"]
    
    predictions1 = disease_engine.predict_diseases(symptoms1)
    predictions2 = disease_engine.predict_diseases(symptoms2)
    
    if predictions1 and predictions2:
        assert predictions1[0]["disease"] == predictions2[0]["disease"]


def test_predict_diseases_medical_aliases(disease_engine):
    """Test prediction with medical-term symptoms."""
    predictions = disease_engine.predict_diseases(["hyperpyrexia", "dyspnea", "myalgia"])

    assert len(predictions) > 0
    assert any(prediction["matched_symptoms"] > 0 for prediction in predictions)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
