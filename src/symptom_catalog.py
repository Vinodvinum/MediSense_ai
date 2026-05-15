"""
Standard symptom catalog used by the guided chatbot and NLP extractor.

The catalog keeps patient-facing symptom names together with common medical
terms and aliases so users can select symptoms from a list or type naturally.
"""

from __future__ import annotations

import re
from collections import OrderedDict
from typing import Dict, Iterable, List, Set


SYMPTOM_CATEGORIES: Dict[str, List[Dict[str, List[str] | str]]] = {
    "General": [
        {"name": "fever", "terms": ["pyrexia"]},
        {"name": "high fever", "terms": ["hyperpyrexia"]},
        {"name": "low-grade fever", "terms": ["low-grade pyrexia"]},
        {"name": "chills", "terms": ["rigors"]},
        {"name": "fatigue", "terms": ["asthenia"]},
        {"name": "weakness", "terms": ["generalized weakness"]},
        {"name": "malaise", "terms": ["feeling unwell"]},
        {"name": "sweating", "terms": ["diaphoresis"]},
        {"name": "night sweats", "terms": ["nocturnal diaphoresis"]},
        {"name": "weight loss", "terms": ["unintentional weight loss"]},
        {"name": "loss of appetite", "terms": ["anorexia"]},
        {"name": "dehydration", "terms": ["fluid deficit"]},
    ],
    "Respiratory": [
        {"name": "cough", "terms": ["tussis"]},
        {"name": "dry cough", "terms": ["non-productive cough"]},
        {"name": "productive cough", "terms": ["sputum-producing cough"]},
        {"name": "sore throat", "terms": ["pharyngitis"]},
        {"name": "runny nose", "terms": ["rhinorrhea"]},
        {"name": "nasal congestion", "terms": ["blocked nose"]},
        {"name": "sneezing", "terms": ["sternutation"]},
        {"name": "shortness of breath", "terms": ["dyspnea"]},
        {"name": "difficulty breathing", "terms": ["respiratory distress"]},
        {"name": "wheezing", "terms": ["sibilant rhonchi"]},
        {"name": "chest tightness", "terms": ["thoracic tightness"]},
        {"name": "coughing blood", "terms": ["hemoptysis"]},
    ],
    "Pain": [
        {"name": "headache", "terms": ["cephalalgia"]},
        {"name": "severe headache", "terms": ["severe cephalalgia"]},
        {"name": "body pain", "terms": ["body aches"]},
        {"name": "muscle pain", "terms": ["myalgia"]},
        {"name": "joint pain", "terms": ["arthralgia"]},
        {"name": "chest pain", "terms": ["angina-like pain"]},
        {"name": "abdominal pain", "terms": ["abdominalgia"]},
        {"name": "abdominal cramps", "terms": ["colicky pain"]},
        {"name": "back pain", "terms": ["dorsalgia"]},
        {"name": "neck stiffness", "terms": ["nuchal rigidity"]},
        {"name": "ear pain", "terms": ["otalgia"]},
        {"name": "facial pain", "terms": ["facial neuralgia"]},
    ],
    "Gastrointestinal": [
        {"name": "nausea", "terms": ["queasiness"]},
        {"name": "vomiting", "terms": ["emesis"]},
        {"name": "diarrhea", "terms": ["loose stools"]},
        {"name": "constipation", "terms": ["difficult stool passage"]},
        {"name": "heartburn", "terms": ["pyrosis"]},
        {"name": "bloating", "terms": ["abdominal distension"]},
        {"name": "blood in stool", "terms": ["hematochezia"]},
        {"name": "black stool", "terms": ["melena"]},
        {"name": "blood in vomit", "terms": ["hematemesis"]},
    ],
    "Neurological": [
        {"name": "dizziness", "terms": ["vertigo"]},
        {"name": "fainting", "terms": ["syncope"]},
        {"name": "confusion", "terms": ["altered mental status"]},
        {"name": "seizure", "terms": ["convulsion"]},
        {"name": "numbness", "terms": ["paresthesia"]},
        {"name": "weakness on one side", "terms": ["hemiparesis"]},
        {"name": "sudden paralysis", "terms": ["acute paralysis"]},
        {"name": "slurred speech", "terms": ["dysarthria"]},
        {"name": "loss of balance", "terms": ["ataxia"]},
        {"name": "light sensitivity", "terms": ["photophobia"]},
        {"name": "blurred vision", "terms": ["visual blurring"]},
    ],
    "Cardiovascular": [
        {"name": "palpitations", "terms": ["awareness of heartbeat"]},
        {"name": "rapid heartbeat", "terms": ["tachycardia"]},
        {"name": "slow heartbeat", "terms": ["bradycardia"]},
        {"name": "leg swelling", "terms": ["pedal edema"]},
        {"name": "blue lips", "terms": ["cyanosis"]},
        {"name": "high blood pressure", "terms": ["hypertension"]},
    ],
    "Skin and Allergy": [
        {"name": "rash", "terms": ["exanthem"]},
        {"name": "itching", "terms": ["pruritus"]},
        {"name": "hives", "terms": ["urticaria"]},
        {"name": "swelling", "terms": ["edema"]},
        {"name": "facial swelling", "terms": ["angioedema"]},
        {"name": "skin redness", "terms": ["erythema"]},
        {"name": "bruising", "terms": ["ecchymosis"]},
        {"name": "yellow skin", "terms": ["jaundice"]},
    ],
    "Urinary and Endocrine": [
        {"name": "frequent urination", "terms": ["polyuria"]},
        {"name": "painful urination", "terms": ["dysuria"]},
        {"name": "blood in urine", "terms": ["hematuria"]},
        {"name": "reduced urination", "terms": ["oliguria"]},
        {"name": "thirst", "terms": ["polydipsia"]},
        {"name": "excessive hunger", "terms": ["polyphagia"]},
    ],
    "Ear, Nose, Throat, Eye": [
        {"name": "loss of taste", "terms": ["ageusia"]},
        {"name": "loss of smell", "terms": ["anosmia"]},
        {"name": "eye redness", "terms": ["conjunctival injection"]},
        {"name": "watery eyes", "terms": ["epiphora"]},
        {"name": "itchy eyes", "terms": ["ocular pruritus"]},
        {"name": "ear discharge", "terms": ["otorrhea"]},
        {"name": "ringing in ears", "terms": ["tinnitus"]},
    ],
}


SYMPTOM_ALIASES: Dict[str, str] = {
    "temperature": "fever",
    "temp": "fever",
    "high temperature": "high fever",
    "very high fever": "high fever",
    "hyperpyrexia": "high fever",
    "pyrexia": "fever",
    "febrile": "fever",
    "rigor": "chills",
    "rigors": "chills",
    "diaphoresis": "sweating",
    "body ache": "body pain",
    "body aches": "body pain",
    "myalgia": "muscle pain",
    "arthralgia": "joint pain",
    "cephalalgia": "headache",
    "migraine-like headache": "severe headache",
    "dyspnea": "shortness of breath",
    "dyspnoea": "shortness of breath",
    "breathlessness": "shortness of breath",
    "sob": "shortness of breath",
    "respiratory distress": "difficulty breathing",
    "rhinorrhea": "runny nose",
    "blocked nose": "nasal congestion",
    "stuffy nose": "nasal congestion",
    "pharyngitis": "sore throat",
    "non productive cough": "dry cough",
    "non-productive cough": "dry cough",
    "sputum": "productive cough",
    "hemoptysis": "coughing blood",
    "haemoptysis": "coughing blood",
    "angina": "chest pain",
    "stomach pain": "abdominal pain",
    "tummy pain": "abdominal pain",
    "belly pain": "abdominal pain",
    "loose motion": "diarrhea",
    "loose motions": "diarrhea",
    "loose stools": "diarrhea",
    "emesis": "vomiting",
    "vomitting": "vomiting",
    "pyrosis": "heartburn",
    "hematochezia": "blood in stool",
    "melena": "black stool",
    "haematemesis": "blood in vomit",
    "hematemesis": "blood in vomit",
    "vertigo": "dizziness",
    "syncope": "fainting",
    "blackout": "fainting",
    "altered mental status": "confusion",
    "convulsion": "seizure",
    "convulsions": "seizure",
    "paresthesia": "numbness",
    "paraesthesia": "numbness",
    "hemiparesis": "weakness on one side",
    "facial droop": "weakness on one side",
    "dysarthria": "slurred speech",
    "ataxia": "loss of balance",
    "photophobia": "light sensitivity",
    "tachycardia": "rapid heartbeat",
    "bradycardia": "slow heartbeat",
    "pedal edema": "leg swelling",
    "pedal oedema": "leg swelling",
    "cyanosis": "blue lips",
    "hypertension": "high blood pressure",
    "pruritus": "itching",
    "urticaria": "hives",
    "angioedema": "facial swelling",
    "erythema": "skin redness",
    "ecchymosis": "bruising",
    "jaundice": "yellow skin",
    "polyuria": "frequent urination",
    "dysuria": "painful urination",
    "hematuria": "blood in urine",
    "haematuria": "blood in urine",
    "oliguria": "reduced urination",
    "polydipsia": "thirst",
    "polyphagia": "excessive hunger",
    "ageusia": "loss of taste",
    "anosmia": "loss of smell",
    "conjunctivitis": "eye redness",
    "epiphora": "watery eyes",
    "ocular pruritus": "itchy eyes",
    "otorrhea": "ear discharge",
    "tinnitus": "ringing in ears",
}


def _normalize_text(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9\s-]", " ", value)
    value = value.replace("-", " ")
    return re.sub(r"\s+", " ", value).strip()


def get_symptom_categories() -> Dict[str, List[str]]:
    """Return category names mapped to canonical symptom names."""
    return {
        category: [str(item["name"]) for item in symptoms]
        for category, symptoms in SYMPTOM_CATEGORIES.items()
    }


def get_symptom_terms(name: str) -> List[str]:
    """Return medical terms for a canonical symptom."""
    normalized_name = _normalize_text(name)
    for symptoms in SYMPTOM_CATEGORIES.values():
        for symptom in symptoms:
            if _normalize_text(str(symptom["name"])) == normalized_name:
                return [str(term) for term in symptom.get("terms", [])]
    return []


def format_symptom_label(name: str) -> str:
    """Format a symptom for the UI with one medical term when available."""
    terms = get_symptom_terms(name)
    title = name.title()
    return f"{title} ({terms[0]})" if terms else title


def all_canonical_symptoms() -> Set[str]:
    """Return all canonical symptoms in the catalog."""
    names: Set[str] = set()
    for symptoms in SYMPTOM_CATEGORIES.values():
        for symptom in symptoms:
            names.add(_normalize_text(str(symptom["name"])))
    return names


def all_symptom_terms() -> Set[str]:
    """Return canonical symptom names, medical terms, and aliases."""
    terms = set(all_canonical_symptoms())
    for symptoms in SYMPTOM_CATEGORIES.values():
        for symptom in symptoms:
            for term in symptom.get("terms", []):
                terms.add(_normalize_text(str(term)))
    terms.update(_normalize_text(alias) for alias in SYMPTOM_ALIASES)
    return {term for term in terms if term}


def canonicalize_symptom(value: str) -> str:
    """Convert an alias or medical term into the app's canonical symptom name."""
    normalized = _normalize_text(value)
    if not normalized:
        return ""

    if normalized in SYMPTOM_ALIASES:
        return SYMPTOM_ALIASES[normalized]

    for canonical in all_canonical_symptoms():
        if normalized == canonical:
            return canonical
        if normalized in [_normalize_text(term) for term in get_symptom_terms(canonical)]:
            return canonical

    return normalized


def canonicalize_symptoms(values: Iterable[str]) -> List[str]:
    """Canonicalize and de-duplicate symptoms while preserving order."""
    unique = OrderedDict()
    for value in values:
        canonical = canonicalize_symptom(value)
        if canonical:
            unique[canonical] = None

    symptoms = list(unique)
    if "high fever" in symptoms and "fever" in symptoms:
        symptoms.remove("fever")
    if "low grade fever" in symptoms and "fever" in symptoms:
        symptoms.remove("fever")
    return symptoms
