#!/usr/bin/env python
"""Quick test of chatbot workflow."""

from src.nlp_extractor import NLPExtractor
from src.disease_engine import DiseaseEngine
from src.emergency_detector import EmergencyDetector
from src.specialist import SpecialistRecommender

print("=" * 60)
print("🏥 MediSense AI - Chatbot Workflow Test")
print("=" * 60)

# Initialize modules
extractor = NLPExtractor()
engine = DiseaseEngine()
detector = EmergencyDetector()
specialist = SpecialistRecommender()

# Test case 1: Common illness
print("\n✓ Test 1: Common Illness")
print("-" * 60)
text1 = "I have high fever for 2 days, sore throat and body aches"
print(f"Input: {text1}")
symptoms1 = extractor.extract_symptoms(extractor.preprocess_text(text1))
print(f"Detected symptoms: {symptoms1}")
preds1 = engine.predict_diseases(symptoms1)
if preds1:
    print(f"Top disease: {preds1[0]['disease']} ({preds1[0]['confidence']:.1f}%)")
    spec1 = specialist.get_top_specialist(preds1)
    print(f"Recommended specialist: {spec1}")
print(f"Emergency: {detector.is_emergency(symptoms1)}")

# Test case 2: Emergency symptoms
print("\n✓ Test 2: Emergency Symptoms")
print("-" * 60)
text2 = "chest pain, shortness of breath, dizziness"
print(f"Input: {text2}")
symptoms2 = extractor.extract_symptoms(extractor.preprocess_text(text2))
print(f"Detected symptoms: {symptoms2}")
is_emerg = detector.is_emergency(symptoms2)
print(f"🚨 EMERGENCY DETECTED: {is_emerg}")
if is_emerg:
    print(f"Message: {detector.get_emergency_message(symptoms2)}")

# Test case 3: Complex multi-symptom
print("\n✓ Test 3: Multiple Symptoms")
print("-" * 60)
text3 = "feeling nauseous, vomiting, stomach pain, diarrhea for 3 days"
print(f"Input: {text3}")
symptoms3 = extractor.extract_symptoms(extractor.preprocess_text(text3))
print(f"Detected symptoms: {symptoms3}")
preds3 = engine.predict_diseases(symptoms3)
if preds3:
    print(f"Top 3 predictions:")
    for i, pred in enumerate(preds3[:3], 1):
        print(f"  {i}. {pred['disease']} - {pred['confidence']:.1f}%")

print("\n" + "=" * 60)
print("✅ All workflow tests completed successfully!")
print("=" * 60)
