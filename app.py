"""
MediSense AI - Healthcare Diagnosis Assistant
Main Streamlit application with 6-tab comprehensive healthcare platform.
"""

import streamlit as st
import plotly.graph_objects as go
from typing import List, Dict, Any

from src.nlp_extractor import NLPExtractor
from src.disease_engine import DiseaseEngine
from src.emergency_detector import EmergencyDetector
from src.specialist import SpecialistRecommender
from src.precautions import PrecautionsManager
from src.encyclopedia import MedicalEncyclopedia
from src.hospital_finder import HospitalFinder
from src.lab_reference import LabReference
from src.nutrition import NutritionGuide
from src.config import (
    SIDEBAR_TITLE,
    APP_TITLE,
    MEDICAL_DISCLAIMER,
    USE_MEDICAL_NER
)


# Page configuration
st.set_page_config(
    page_title="MediSense AI",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS styling
st.markdown("""
<style>
    :root {
        --bg-1: #f6f8fc;
        --bg-2: #edf3ff;
        --ink: #122033;
        --muted: #5f6b7a;
        --primary: #1b6ef3;
        --primary-deep: #0f4cb8;
        --accent: #16b8a6;
        --card: rgba(255, 255, 255, 0.78);
        --border: rgba(16, 24, 40, 0.08);
        --shadow: 0 20px 60px rgba(16, 24, 40, 0.10);
    }

    .stApp {
        background:
            radial-gradient(circle at top left, rgba(27, 110, 243, 0.10), transparent 26%),
            radial-gradient(circle at top right, rgba(22, 184, 166, 0.12), transparent 22%),
            linear-gradient(180deg, var(--bg-1) 0%, var(--bg-2) 100%);
        color: var(--ink);
    }

    .block-container {
        padding-top: 1.4rem;
        padding-bottom: 2rem;
    }

    .hero {
        background: linear-gradient(135deg, rgba(255,255,255,0.92), rgba(255,255,255,0.72));
        border: 1px solid var(--border);
        box-shadow: var(--shadow);
        border-radius: 28px;
        padding: 1.5rem 1.75rem;
        margin-bottom: 1rem;
        backdrop-filter: blur(16px);
    }

    .hero h1 {
        margin: 0;
        font-size: 2.5rem;
        line-height: 1.05;
        color: var(--ink);
        letter-spacing: -0.04em;
    }

    .hero p {
        margin: 0.45rem 0 0;
        color: var(--muted);
        font-size: 1rem;
    }

    .hero-pill-row {
        display: flex;
        gap: 0.6rem;
        flex-wrap: wrap;
        margin-top: 1rem;
    }

    .hero-pill {
        background: rgba(27, 110, 243, 0.10);
        color: var(--primary-deep);
        border: 1px solid rgba(27, 110, 243, 0.14);
        border-radius: 999px;
        padding: 0.42rem 0.75rem;
        font-size: 0.88rem;
        font-weight: 600;
    }

    .surface-card {
        background: var(--card);
        border: 1px solid var(--border);
        border-radius: 24px;
        box-shadow: var(--shadow);
        padding: 1.1rem 1.2rem;
        backdrop-filter: blur(18px);
    }

    .section-title {
        font-size: 1.02rem;
        font-weight: 800;
        letter-spacing: -0.02em;
        color: var(--ink);
        margin-bottom: 0.2rem;
    }

    .section-subtitle {
        color: var(--muted);
        font-size: 0.92rem;
        margin-bottom: 0.85rem;
    }

    .metric-card {
        background: linear-gradient(135deg, rgba(255,255,255,0.95), rgba(255,255,255,0.72));
        border: 1px solid var(--border);
        border-radius: 20px;
        padding: 1rem 1.1rem;
        box-shadow: var(--shadow);
        height: 100%;
    }

    .metric-label {
        color: var(--muted);
        font-size: 0.82rem;
        text-transform: uppercase;
        letter-spacing: 0.12em;
        margin-bottom: 0.35rem;
    }

    .metric-value {
        color: var(--ink);
        font-size: 1.5rem;
        font-weight: 800;
        letter-spacing: -0.03em;
    }

    .metric-note {
        color: var(--muted);
        font-size: 0.88rem;
        margin-top: 0.2rem;
    }

    .result-card {
        background: rgba(255,255,255,0.84);
        border: 1px solid var(--border);
        border-radius: 20px;
        padding: 1rem 1.1rem;
        box-shadow: var(--shadow);
        margin-bottom: 0.75rem;
    }

    .emergency-alert {
        background-color: #ff4444;
        color: white;
        padding: 1rem;
        border-radius: 0.5rem;
        font-weight: bold;
        margin: 1rem 0;
    }

    .warning-alert {
        background-color: #ff9800;
        color: white;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 1rem 0;
    }

    div[data-testid="stButton"] > button {
        border-radius: 999px;
        border: 1px solid rgba(27, 110, 243, 0.18);
        background: linear-gradient(135deg, #1b6ef3, #0f4cb8);
        color: white;
        padding: 0.65rem 1rem;
        font-weight: 700;
        box-shadow: 0 10px 24px rgba(15, 76, 184, 0.20);
        transition: transform 0.18s ease, box-shadow 0.18s ease;
    }

    div[data-testid="stButton"] > button:hover {
        transform: translateY(-1px);
        box-shadow: 0 14px 30px rgba(15, 76, 184, 0.25);
    }

    div[data-testid="stTextArea"] textarea {
        border-radius: 18px;
        border: 1px solid rgba(16, 24, 40, 0.12);
        background: rgba(255, 255, 255, 0.84);
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 0.5rem;
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 999px;
        padding: 0.55rem 0.95rem;
        background: rgba(255,255,255,0.75);
    }
    /* stronger custom background to make UI more distinctive */
    .stApp::before {
        content: "";
        position: absolute;
        inset: 0;
        background: linear-gradient(120deg, rgba(11,76,120,0.04), rgba(27,110,243,0.03));
        pointer-events: none;
        z-index: -1;
    }
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def initialize_modules():
    """Initialize and cache all AI modules."""
    extractor = NLPExtractor(use_medical_model=USE_MEDICAL_NER)
    engine = DiseaseEngine()
    emergency_detector = EmergencyDetector()
    specialist_recommender = SpecialistRecommender()
    precautions_manager = PrecautionsManager()
    encyclopedia = MedicalEncyclopedia()
    hospital_finder = HospitalFinder()
    lab_reference = LabReference()
    nutrition_guide = NutritionGuide()
    
    return {
        "extractor": extractor,
        "engine": engine,
        "emergency_detector": emergency_detector,
        "specialist_recommender": specialist_recommender,
        "precautions_manager": precautions_manager,
        "encyclopedia": encyclopedia,
        "hospital_finder": hospital_finder,
        "lab_reference": lab_reference,
        "nutrition_guide": nutrition_guide
    }


def create_confidence_chart(predictions: List[Dict[str, Any]]) -> go.Figure:
    """Create a Plotly bar chart for disease confidence scores."""
    if not predictions:
        return go.Figure()
    
    diseases = [p["disease"] for p in predictions]
    confidences = [p["confidence"] for p in predictions]
    
    colors = ['#ff4444' if c > 80 else '#ff9800' if c > 50 else '#4caf50' for c in confidences]
    
    fig = go.Figure(data=[
        go.Bar(
            x=diseases,
            y=confidences,
            marker=dict(color=colors),
            text=[f'{c:.1f}%' for c in confidences],
            textposition='auto',
            hovertemplate='<b>%{x}</b><br>Confidence: %{y:.2f}%<extra></extra>'
        )
    ])
    
    fig.update_layout(
        title=dict(text="Disease Confidence Scores", font=dict(size=22, color="#122033")),
        xaxis_title="Disease",
        yaxis_title="Confidence (%)",
        height=400,
        showlegend=False,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(255,255,255,0.70)",
        margin=dict(l=10, r=10, t=60, b=20),
        yaxis=dict(range=[0, 100], gridcolor="rgba(16,24,40,0.08)")
    )
    
    return fig


def render_hero() -> None:
    """Render the hero section."""
    st.markdown(
        """
        <div class="hero">
            <h1>MediSense AI</h1>
            <p>Comprehensive healthcare platform with AI diagnosis, medical encyclopedia, hospital finder, and nutrition guidance.</p>
            <div class="hero-pill-row">
                <span class="hero-pill">💬 AI Symptom Analysis</span>
                <span class="hero-pill">📚 Medical Encyclopedia</span>
                <span class="hero-pill">🏨 Hospital Finder</span>
                <span class="hero-pill">🥗 Nutrition Guide</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_metric(label: str, value: str, note: str) -> None:
    """Render a stat card."""
    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
            <div class="metric-note">{note}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_quick_case_buttons() -> None:
    """Render preset symptom examples."""
    st.markdown("<div class='section-title'>Quick examples</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>Try a sample case to see the analysis.</div>", unsafe_allow_html=True)

    samples = {
        "Flu-like": "I have fever, chills, cough, sore throat, and body pain.",
        "Emergency": "I have chest pain, shortness of breath, and dizziness.",
        "Digestive": "I feel nausea, vomiting, abdominal pain, and diarrhea."
    }

    cols = st.columns(len(samples))
    for idx, (label, sample_text) in enumerate(samples.items()):
        with cols[idx]:
            if st.button(label, key=f"sample_{idx}", use_container_width=True):
                st.session_state.symptom_input = sample_text
                st.rerun()


def display_symptoms(symptoms: List[str]) -> None:
    """Display extracted symptoms."""
    if symptoms:
        st.markdown("<div class='section-title'>Extracted symptoms</div>", unsafe_allow_html=True)
        st.markdown("<div class='section-subtitle'>Detected by NLP backend.</div>", unsafe_allow_html=True)
        cols = st.columns(5 if len(symptoms) > 1 else 1)
        for i, symptom in enumerate(symptoms[:5]):
            with cols[i % len(cols)]:
                st.markdown(f"<div class='result-card'>🔹 {symptom}</div>", unsafe_allow_html=True)

        if len(symptoms) > 5:
            st.caption(f"And {len(symptoms) - 5} more symptom(s).")
    else:
        st.warning("No symptoms detected. Please provide more detailed information.")


def display_predictions(predictions: List[Dict[str, Any]]) -> None:
    """Display disease predictions in a table format."""
    if not predictions:
        st.warning("No diseases matched the provided symptoms.")
        return
    
    st.markdown("<div class='section-title'>Top predicted diseases</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>Sorted by confidence score.</div>", unsafe_allow_html=True)
    st.caption("Example: If 'Influenza' shows 78.2% confidence and severity 'moderate', consider testing and consulting a GP or urgent care depending on symptoms.")
    
    table_data = []
    for i, pred in enumerate(predictions, 1):
        severity_color = {
            "mild": "🟢",
            "moderate": "🟡",
            "high": "🔴"
        }.get(pred.get("severity", "unknown"), "⚫")
        
        table_data.append({
            "Rank": i,
            "Disease": pred["disease"],
            "Confidence": f"{pred['confidence']:.1f}%",
            "Severity": f"{severity_color} {pred.get('severity', 'N/A').title()}",
            "Matched": f"{pred['matched_symptoms']}/{pred['total_symptoms']}"
        })
    
    st.table(table_data)


def display_emergency_alert(modules: Dict, symptoms: List[str]) -> bool:
    """Display emergency alert if needed."""
    detector = modules["emergency_detector"]
    
    if detector.is_emergency(symptoms):
        message = detector.get_emergency_message(symptoms)
        st.markdown(f'<div class="emergency-alert">{message}</div>', unsafe_allow_html=True)
        
        guidance = detector.get_guidance(symptoms)
        st.markdown(f'<div class="warning-alert">**GUIDANCE:** {guidance}</div>', unsafe_allow_html=True)
        
        return True
    return False


def display_specialist_recommendation(modules: Dict, predictions: List[Dict]) -> None:
    """Display recommended specialist based on predictions."""
    recommender = modules["specialist_recommender"]
    specialist = recommender.get_top_specialist(predictions)
    
    if specialist:
        st.markdown("<div class='section-title'>Recommended specialist</div>", unsafe_allow_html=True)
        st.markdown(f"<div class='result-card'>👨‍⚕️ <strong>{specialist}</strong></div>", unsafe_allow_html=True)


def display_precautions(modules: Dict, predictions: List[Dict]) -> None:
    """Display precautions and care recommendations."""
    precautions_manager = modules["precautions_manager"]
    precautions = precautions_manager.get_combined_precautions(predictions)
    
    if precautions:
        st.markdown("<div class='section-title'>Precautions & care recommendations</div>", unsafe_allow_html=True)
        for i, precaution in enumerate(precautions, 1):
            st.markdown(f"<div class='result-card'>{i}. {precaution}</div>", unsafe_allow_html=True)
    else:
        st.info("No specific precautions available.")


def render_encyclopedia_tab(modules: Dict) -> None:
    """Render medical encyclopedia tab."""
    st.markdown("<div class='section-title'>🏥 Medical Encyclopedia</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>Search for diseases, symptoms, medications, and first aid information.</div>", unsafe_allow_html=True)
    
    encyclopedia = modules["encyclopedia"]
    
    st.markdown("**How to use:** Type a disease, symptom, medication, or first-aid topic. Example: 'diabetes', 'shortness of breath', 'paracetamol'.")
    search_type = st.selectbox("Search for:", ["Disease", "Symptom", "Medication", "First Aid"], key="enc_search_type")
    search_query = st.text_input("Enter search term...", placeholder="Example: diabetes, fever, paracetamol", key="enc_search")
    
    if search_query:
        if search_type == "Disease":
            result = encyclopedia.search_disease(search_query)
            if result:
                st.markdown(f"### {result.get('name', 'Disease')}")
                st.markdown(f"**Description:** {result.get('description', 'N/A')}")
                if result.get('symptoms'):
                    st.markdown(f"**Symptoms:** {', '.join(result.get('symptoms', []))}")
                if result.get('treatment'):
                    st.markdown(f"**Treatment:** {result.get('treatment', 'N/A')}")
                if result.get('prevention'):
                    st.markdown(f"**Prevention:** {result.get('prevention', 'N/A')}")
            else:
                st.warning("Disease not found.")
        
        elif search_type == "Symptom":
            result = encyclopedia.search_symptom(search_query)
            if result:
                st.markdown(f"### {result.get('name', 'Symptom')}")
                st.markdown(f"**Definition:** {result.get('definition', 'N/A')}")
                diseases_with_symptom = encyclopedia.get_disease_by_symptom(search_query)
                if diseases_with_symptom:
                    st.markdown("**Associated conditions:**")
                    for disease in diseases_with_symptom:
                        st.markdown(f"- {disease}")
            else:
                st.warning("Symptom not found.")
        
        elif search_type == "Medication":
            result = encyclopedia.search_medication(search_query)
            if result:
                st.markdown(f"### {result.get('name', 'Medication')}")
                if result.get('dosage'):
                    st.markdown(f"**Dosage:** {result.get('dosage', 'N/A')}")
                if result.get('uses'):
                    st.markdown(f"**Uses:** {result.get('uses', 'N/A')}")
            else:
                st.warning("Medication not found.")
        
        elif search_type == "First Aid":
            result = encyclopedia.get_first_aid(search_query)
            if result:
                st.markdown(f"### {result.get('condition', 'First Aid')}")
                if result.get('steps'):
                    st.markdown("**Steps:**")
                    for i, step in enumerate(result.get('steps', []), 1):
                        st.markdown(f"{i}. {step}")
            else:
                st.warning("First aid info not found.")
    else:
        st.info("Enter a search query to find medical information.")


def render_hospital_finder_tab(modules: Dict) -> None:
    """Render hospital finder tab (Mysuru area only)."""
    st.markdown("<div class='section-title'>🏨 Hospital Finder - Mysuru Area</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>Find hospitals and medical facilities in Mysuru.</div>", unsafe_allow_html=True)
    
    hospital_finder = modules["hospital_finder"]
    
    st.markdown("**Tip:** Use 'Emergency Services' to quickly list 24/7 hospitals. Example: select 'Specialty' → 'Cardiology' to find heart care centers.")
    search_type = st.selectbox("Search by:", ["Specialty", "Category", "All Hospitals", "Emergency Services"], key="hosp_search_type")
    
    if search_type == "Specialty":
        specialties = hospital_finder.get_all_specialties()
        selected_specialty = st.selectbox("Select specialty:", specialties, key="hosp_specialty")
        hospitals = hospital_finder.search_by_specialty(selected_specialty)
        
        if hospitals:
            st.markdown(f"### {len(hospitals)} hospital(s) offering {selected_specialty}")
            for hospital in hospitals:
                with st.expander(f"🏥 {hospital.get('name')} ({hospital.get('category')})"):
                    st.markdown(f"**Phone:** {hospital.get('phone')}")
                    st.markdown(f"**Address:** {hospital.get('address')}")
                    st.markdown(f"**Beds:** {hospital.get('beds')}, **ICU:** {hospital.get('icu_beds')}")
                    if hospital.get('website'):
                        st.markdown(f"**Website:** {hospital.get('website')}")
        else:
            st.warning("No hospitals found for this specialty.")
    
    elif search_type == "Category":
        category = st.selectbox("Select category:", ["Government", "Private"], key="hosp_category")
        hospitals = hospital_finder.search_by_category(category)
        
        if hospitals:
            st.markdown(f"### {category} Hospitals ({len(hospitals)} found)")
            for hospital in hospitals:
                with st.expander(f"🏥 {hospital.get('name')}"):
                    st.markdown(f"**Specialties:** {', '.join(hospital.get('specialties', []))}")
                    st.markdown(f"**Phone:** {hospital.get('phone')}")
                    st.markdown(f"**Address:** {hospital.get('address')}")
        else:
            st.warning("No hospitals found.")
    
    elif search_type == "All Hospitals":
        hospitals = hospital_finder.get_all_hospitals()
        st.markdown(f"### All Hospitals in Mysuru ({len(hospitals)} found)")
        for hospital in hospitals:
            with st.expander(f"🏥 {hospital.get('name')} - {hospital.get('category')}"):
                st.markdown(f"**Specialties:** {', '.join(hospital.get('specialties', []))}")
                st.markdown(f"**Phone:** {hospital.get('phone')}")
                st.markdown(f"**Address:** {hospital.get('address')}")
    
    elif search_type == "Emergency Services":
        hospitals = hospital_finder.get_emergency_hospitals()
        st.markdown(f"### 24/7 Emergency Services ({len(hospitals)} found)")
        for hospital in hospitals:
            with st.expander(f"🚨 {hospital.get('name')} - {hospital.get('category')}"):
                st.markdown(f"**Phone:** {hospital.get('phone')}")
                st.markdown(f"**Address:** {hospital.get('address')}")
                st.markdown(f"**ICU Beds:** {hospital.get('icu_beds')}")


def render_lab_reference_tab(modules: Dict) -> None:
    """Render lab test reference tab."""
    st.markdown("<div class='section-title'>🔬 Lab Test Reference</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>Lab test ranges, interpretations, and guidelines.</div>", unsafe_allow_html=True)
    
    lab_reference = modules["lab_reference"]
    
    st.markdown("**Example:** Select 'Complete Blood Count (CBC)' to see normal ranges and interpretation. Use this to understand common tests before visiting a lab.")
    test_names = lab_reference.get_test_names()
    selected_test = st.selectbox("Select a lab test:", test_names, key="lab_test")
    
    if selected_test:
        test = lab_reference.search_test(selected_test)
        
        if test:
            st.markdown(f"### {test.get('name')}")
            st.markdown(f"**Description:** {test.get('description', 'N/A')}")
            st.markdown(f"**Normal Range:** {test.get('normal_range', 'N/A')}")
            st.markdown(f"**Unit:** {test.get('unit', 'N/A')}")
            st.markdown(f"**Preparation:** {test.get('preparation', 'N/A')}")
            
            if test.get('interpretation'):
                st.markdown("**Interpretation:**")
                for key, value in test.get('interpretation', {}).items():
                    st.markdown(f"- **{key.replace('_', ' ').title()}:** {value}")


def render_nutrition_tab(modules: Dict) -> None:
    """Render nutrition guide tab."""
    st.markdown("<div class='section-title'>🥗 Nutrition Guide</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>Personalized nutrition recommendations for health conditions.</div>", unsafe_allow_html=True)
    
    nutrition_guide = modules["nutrition_guide"]
    
    st.markdown("**Quick example:** Select 'Type 2 Diabetes' to view foods to eat/avoid and meal planning tips.")
    conditions = nutrition_guide.get_all_conditions()
    selected_condition = st.selectbox("Select a condition:", conditions, key="nutrition_condition")
    
    if selected_condition:
        nutrition = nutrition_guide.get_nutrition_for_condition(selected_condition)
        
        if nutrition:
            st.markdown(f"### {nutrition.get('name')}")
            st.markdown(f"**Description:** {nutrition.get('description', 'N/A')}")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### ✓ Foods to Eat")
                foods_to_eat = nutrition.get('foods_to_eat', [])
                for food in foods_to_eat:
                    st.markdown(f"- {food}")
            
            with col2:
                st.markdown("#### ✗ Foods to Avoid")
                foods_to_avoid = nutrition.get('foods_to_avoid', [])
                for food in foods_to_avoid:
                    st.markdown(f"- {food}")
            
            st.markdown("#### 🍽️ Meal Planning Tips")
            tips = nutrition.get('meal_plan_tips', [])
            for tip in tips:
                st.markdown(f"- {tip}")


def render_about_tab() -> None:
    """Render about tab."""
    st.markdown("<div class='section-title'>ℹ️ About MediSense AI</div>", unsafe_allow_html=True)
    
    st.markdown("""
    ### Comprehensive Healthcare Platform
    
    **MediSense AI** provides:
    
    - **💬 AI Symptom Analysis** - Smart symptom extraction and disease prediction
    - **📚 Medical Encyclopedia** - Searchable medical information database
    - **🏨 Hospital Finder** - Locate hospitals in Mysuru by specialty
    - **🔬 Lab Reference** - Lab test ranges and interpretations
    - **🥗 Nutrition Guide** - Personalized dietary recommendations
    - **🚨 Emergency Detection** - Identifies critical symptoms
    
    ### Technologies
    
    - **Python 3.12+** - Core runtime
    - **Streamlit** - Web framework
    - **spaCy & Transformers** - NLP engine
    - **Plotly** - Data visualization
    - **JSON** - Data storage
    
    ### Disclaimer
    """)
    
    st.markdown(MEDICAL_DISCLAIMER)
    
    st.markdown("""
    ---
    **Version:** 2.0.0 | **Status:** Production Ready
    """)

def render_user_guide_tab(modules: Dict) -> None:
    """Render the user guide tab describing inputs, outputs, and examples for every tab."""
    st.markdown("<div class='section-title'>📘 User Guide</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>How to use each tab, accepted inputs, and example workflows.</div>", unsafe_allow_html=True)

    # Chatbot / Symptom Analysis
    st.markdown("**💬 Chatbot (Symptom Analysis)**")
    st.markdown("- Input: Free-text description of symptoms. Be specific (include duration, severity, location).")
    st.markdown("- Example: 'I have a high fever for 2 days, sore throat and body aches.'")
    st.markdown("- Output: Detected symptoms, predicted conditions (with confidence), emergency alerts, specialist recommendation.")

    # Encyclopedia
    st.markdown("**📚 Medical Encyclopedia**")
    st.markdown("- Input: Single-word or short phrase (disease, symptom, medication, or first-aid topic).")
    st.markdown("- Example queries: 'asthma', 'shortness of breath', 'ibuprofen', 'burn first aid'")
    st.markdown("- Output: Definitions, symptoms, treatments, prevention, and stepwise first-aid instructions.")

    # Hospital Finder
    st.markdown("**🏨 Hospital Finder (Mysuru)**")
    st.markdown("- Input: Choose 'Specialty' or 'Category' from dropdowns; 'Emergency Services' lists 24/7 hospitals.")
    st.markdown("- Example: Select 'Specialty' → 'Pediatrics' to find children's hospitals and contact details.")

    # Lab Reference
    st.markdown("**🔬 Lab Reference**")
    st.markdown("- Input: Select a lab test from the list.")
    st.markdown("- Example: 'Lipid Panel' shows normal ranges, units, and typical interpretation notes.")

    # Nutrition Guide
    st.markdown("**🥗 Nutrition Guide**")
    st.markdown("- Input: Pick a health condition to receive recommended foods and meal planning tips.")
    st.markdown("- Example: Choose 'Hypertension' to get sodium-reduction tips and heart-healthy foods.")

    # About / Safety
    st.markdown("**ℹ️ About & Safety**")
    st.markdown("- The app provides educational information and not a medical diagnosis. Always consult a clinician for definitive care.")

    st.markdown("---")
    st.markdown("If you want, paste a sample symptom description into the Chatbot tab and press 'Analyze Symptoms' to try a full workflow.")
 
def render_footer() -> None:
    """Render a small footer at the bottom of the app."""
    st.markdown(
        "<div style='text-align:center; margin-top:1.5rem; color:#6b7280; font-size:0.9rem;'>Built by Manoj SM</div>",
        unsafe_allow_html=True,
    )

def main():
    """Main Streamlit application with 7-tab interface (includes User Guide)."""
    
    # Initialize modules
    modules = initialize_modules()
    
    # Sidebar
    with st.sidebar:
        st.markdown(f"## {SIDEBAR_TITLE}")
        st.caption("AI-powered healthcare assistance platform")
        st.markdown("---")
        st.markdown("### System Status")
        st.markdown(
            f"""
            <div class='result-card'>
                <strong>NLP Backend</strong><br/>
                {modules['extractor'].backend_name}<br/>
                <small>Model: {modules['extractor'].model_name}</small>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown("---")
        st.markdown(MEDICAL_DISCLAIMER)
    
    # Hero section
    render_hero()
    
    # Main tabs
    tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
        "💬 Chatbot",
        "📚 Medical Encyclopedia",
        "🏨 Hospital Finder",
        "🔬 Lab Reference",
        "🥗 Nutrition Guide",
        "📘 User Guide",
        "ℹ️ About"
    ])
    
    # Tab 1: Chatbot
    with tab1:
        st.markdown("<div class='surface-card'>", unsafe_allow_html=True)
        st.markdown("<div class='section-title'>Symptom Analysis & Chatbot</div>", unsafe_allow_html=True)
        st.markdown("<div class='section-subtitle'>Describe symptoms for AI analysis and disease prediction.</div>", unsafe_allow_html=True)
        render_quick_case_buttons()

        if "symptom_input" not in st.session_state:
            st.session_state.symptom_input = ""
        
        user_input = st.text_area(
            "Enter your symptoms:",
            height=160,
            placeholder="Example: I have fever, headache, and body pain.",
            label_visibility="collapsed",
            key="symptom_input"
        )
        
        col1, col2 = st.columns([1.2, 1])
        with col1:
            analyze_button = st.button("🔬 Analyze Symptoms", use_container_width=True)
        with col2:
            clear_button = st.button("🔄 Clear", use_container_width=True)
        
        if clear_button:
            st.session_state.symptom_input = ""
            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)
        
        if analyze_button and user_input.strip():
            extractor = modules["extractor"]
            preprocessed_text = extractor.preprocess_text(user_input)
            symptoms = extractor.extract_symptoms(preprocessed_text)
            
            if not symptoms:
                st.error("❌ No symptoms detected. Please be more specific.")
            else:
                engine = modules["engine"]
                predictions = engine.predict_diseases(symptoms)

                emergency_detected = display_emergency_alert(modules, symptoms)
                top_confidence = predictions[0]["confidence"] if predictions else 0

                summary_cols = st.columns(3)
                with summary_cols[0]:
                    render_metric("Symptoms", str(len(symptoms)), "Detected")
                with summary_cols[1]:
                    render_metric("Top confidence", f"{top_confidence:.1f}%", "Best match")
                with summary_cols[2]:
                    render_metric("Emergency", "Yes" if emergency_detected else "No", "Alert status")

                inner_tabs = st.tabs(["Summary", "Predictions", "Care Plan"])

                with inner_tabs[0]:
                    display_symptoms(symptoms)
                    if predictions:
                        st.markdown("<div class='section-title'>Top match</div>", unsafe_allow_html=True)
                        st.markdown(f"<div class='result-card'><strong>{predictions[0]['disease']}</strong> ({predictions[0]['confidence']:.1f}%)</div>", unsafe_allow_html=True)

                with inner_tabs[1]:
                    if predictions:
                        display_predictions(predictions)
                        st.plotly_chart(create_confidence_chart(predictions), use_container_width=True)
                    else:
                        st.warning("No diseases matched.")

                with inner_tabs[2]:
                    if predictions:
                        display_specialist_recommendation(modules, predictions)
                        display_precautions(modules, predictions)
                    else:
                        st.info("No care plan available.")

                st.markdown("<div class='result-card'>ℹ️ **For diagnosis: Consult a healthcare professional.**</div>", unsafe_allow_html=True)
        
        elif analyze_button and not user_input.strip():
            st.warning("⚠️ Please enter symptoms.")
    
    with tab2:
        render_encyclopedia_tab(modules)
    
    with tab3:
        render_hospital_finder_tab(modules)
    
    with tab4:
        render_lab_reference_tab(modules)
    
    with tab5:
        render_nutrition_tab(modules)
    
    with tab6:
        render_user_guide_tab(modules)

    with tab7:
        render_about_tab()
        render_footer()


if __name__ == "__main__":
    main()
