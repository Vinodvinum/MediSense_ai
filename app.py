"""
MediSense AI - Healthcare Diagnosis Assistant
Main Streamlit application with 6-tab comprehensive healthcare platform.
"""

import html

import streamlit as st
import plotly.graph_objects as go
from typing import List, Dict, Any

from src.deepseek_client import DeepSeekClient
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
    MEDICAL_DISCLAIMER,
    USE_MEDICAL_NER
)
from src.symptom_catalog import (
    canonicalize_symptoms,
    format_symptom_label,
    get_symptom_categories,
)


# Page configuration
st.set_page_config(
    page_title="MediSense AI",
    page_icon="M",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS styling with Dark Mode Support
st.markdown("""
<style>
    :root {
        /* Classic Indian Design Colors - Light Mode */
        --saffron: #FF9933;
        --white: #FFFFFF;
        --green: #138808;
        --gold: #D4AF37;
        --deep-saffron: #E07E1C;
        --deep-green: #0B5C06;
        --cream: #F5F1E8;
        --ink: #1A1A1A;
        --muted: #666666;
        --card: #FFFBF5;
        --border: #E8D7C6;
        --shadow: 0 8px 24px rgba(26, 26, 26, 0.12);
    }

    /* Dark mode adjustments */
    @media (prefers-color-scheme: dark) {
        :root {
            --ink: #FFFFFF;
            --muted: #CCCCCC;
            --card: #2D2D2D;
            --border: #404040;
            --shadow: 0 8px 24px rgba(0, 0, 0, 0.5);
        }
        
        .stApp {
            background: linear-gradient(135deg, #1A1A1A 0%, #242424 50%, #1F1F1F 100%) !important;
            color: #FFFFFF !important;
        }
    }

    .stApp {
        background: linear-gradient(135deg, #F5F1E8 0%, #FFFBF5 50%, #F9F6F1 100%);
        color: var(--ink);
    }

    .block-container {
        padding-top: 1.4rem;
        padding-bottom: 2rem;
    }

    .hero {
        background: linear-gradient(135deg, #FF9933 0%, #E07E1C 100%);
        border: 2px solid #D4AF37;
        box-shadow: var(--shadow);
        border-radius: 12px;
        padding: 1.25rem 1.35rem;
        margin-bottom: 1rem;
        color: #FFFFFF;
    }

    .hero h1 {
        margin: 0;
        font-size: 2.1rem;
        line-height: 1.12;
        color: #FFFFFF;
        letter-spacing: 0;
        font-weight: 900;
        text-shadow: 0 2px 4px rgba(0, 0, 0, 0.2);
    }

    .hero p {
        margin: 0.45rem 0 0;
        color: #FFFBF5;
        font-size: 1rem;
        font-weight: 500;
    }

    .hero-pill-row {
        display: flex;
        gap: 0.6rem;
        flex-wrap: wrap;
        margin-top: 1rem;
    }

    .hero-pill {
        background: #FFFFFF;
        color: #FF9933;
        border: 2px solid #D4AF37;
        border-radius: 20px;
        padding: 0.42rem 0.75rem;
        font-size: 0.88rem;
        font-weight: 600;
        box-shadow: 0 2px 8px rgba(212, 175, 55, 0.15);
    }

    .surface-card {
        background: var(--card);
        border: 1px solid var(--border);
        border-radius: 8px;
        box-shadow: var(--shadow);
        padding: 1.1rem 1.2rem;
        margin-bottom: 1rem;
        color: var(--ink);
    }

    .section-title {
        font-size: 1.02rem;
        font-weight: 800;
        letter-spacing: 0;
        color: var(--ink) !important;
        margin-bottom: 0.2rem;
    }

    .section-subtitle {
        color: var(--muted) !important;
        font-size: 0.92rem;
        margin-bottom: 0.85rem;
    }

    .metric-card {
        background: var(--card);
        border: 2px solid #D4AF37;
        border-radius: 8px;
        padding: 1rem 1.1rem;
        box-shadow: 0 4px 12px rgba(212, 175, 55, 0.15);
        height: 100%;
        color: var(--ink);
    }

    .metric-label {
        color: var(--muted);
        font-size: 0.82rem;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        margin-bottom: 0.35rem;
    }

    .metric-value {
        color: var(--ink);
        font-size: 1.5rem;
        font-weight: 800;
        letter-spacing: 0;
    }

    .metric-note {
        color: var(--muted);
        font-size: 0.88rem;
        margin-top: 0.2rem;
    }

    .result-card {
        background: var(--card);
        border-left: 4px solid #FF9933;
        border-radius: 8px;
        padding: 1rem 1.1rem;
        margin-bottom: 0.75rem;
        box-shadow: 0 2px 8px rgba(255, 153, 51, 0.1);
        color: var(--ink);
    }

    .symptom-chip {
        display: inline-flex;
        align-items: center;
        background: #ecfdf5;
        color: #065f46;
        border: 1px solid #a7f3d0;
        border-radius: 8px;
        padding: 0.35rem 0.55rem;
        font-size: 0.88rem;
        font-weight: 650;
        margin: 0 0.35rem 0.35rem 0;
    }

    .chat-row {
        display: flex;
        margin: 0.75rem 0;
    }

    .chat-row.user {
        justify-content: flex-end;
    }

    .chat-bubble {
        max-width: 84%;
        border-radius: 8px;
        padding: 0.85rem 0.95rem;
        border: 1px solid var(--border);
        line-height: 1.5;
        color: var(--ink);
    }

    .chat-bubble.assistant {
        background: #ffffff;
        color: #1A1A1A;
    }

    .chat-bubble.user {
        background: #ecfeff;
        color: #164e63;
        border-color: #a5f3fc;
    }

    @media (prefers-color-scheme: dark) {
        .chat-bubble.assistant {
            background: #3D3D3D;
            color: #FFFFFF;
        }
    }

    .emergency-alert {
        background-color: #FEE2E2;
        color: #B91C1C;
        border: 2px solid #FF9933;
        padding: 1rem;
        border-radius: 8px;
        font-weight: bold;
        margin: 1rem 0;
        box-shadow: 0 4px 12px rgba(255, 153, 51, 0.2);
    }

    .warning-alert {
        background-color: #fffbeb;
        color: #92400e;
        border: 1px solid #fde68a;
        padding: 1rem;
        border-radius: 8px;
        margin: 1rem 0;
    }

    @media (prefers-color-scheme: dark) {
        .emergency-alert {
            background-color: #7F1D1D;
            color: #FCA5A5;
            border-color: #FF9933;
        }
        
        .warning-alert {
            background-color: #78350F;
            color: #FCD34D;
            border-color: #D97706;
        }
    }

    div[data-testid="stButton"] > button {
        border-radius: 8px;
        border: 2px solid #D4AF37;
        background: linear-gradient(135deg, #FF9933 0%, #E07E1C 100%);
        color: white;
        padding: 0.65rem 1rem;
        font-weight: 700;
        box-shadow: 0 4px 12px rgba(255, 153, 51, 0.3);
    }

    div[data-testid="stButton"] > button:hover {
        background: linear-gradient(135deg, #E07E1C 0%, #D66F1C 100%);
        border-color: #FFD700;
        box-shadow: 0 6px 16px rgba(255, 153, 51, 0.4);
    }

    div[data-testid="stTextArea"] textarea {
        border-radius: 8px;
        border: 1px solid rgba(16, 24, 40, 0.12);
        background: #ffffff;
        color: #1A1A1A;
    }

    @media (prefers-color-scheme: dark) {
        div[data-testid="stTextArea"] textarea {
            background: #3D3D3D;
            color: #FFFFFF;
            border-color: #505050;
        }
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 0.5rem;
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 8px;
        padding: 0.55rem 0.95rem;
        background: #ffffff;
        border: 1px solid var(--border);
        color: #1A1A1A;
    }

    @media (prefers-color-scheme: dark) {
        .stTabs [data-baseweb="tab"] {
            background: #3D3D3D;
            color: #FFFFFF;
            border-color: #505050;
        }
    }

    .footer {
        text-align: center;
        margin-top: 1.5rem;
        padding: 1rem 0 0.25rem;
        color: #64748b;
        font-size: 0.9rem;
        border-top: 1px solid var(--border);
    }
    
    @media (prefers-color-scheme: dark) {
        .footer {
            color: #B0B0B0;
            border-top-color: #505050;
        }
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
    deepseek_client = DeepSeekClient()
    
    return {
        "extractor": extractor,
        "engine": engine,
        "emergency_detector": emergency_detector,
        "specialist_recommender": specialist_recommender,
        "precautions_manager": precautions_manager,
        "encyclopedia": encyclopedia,
        "hospital_finder": hospital_finder,
        "lab_reference": lab_reference,
        "nutrition_guide": nutrition_guide,
        "deepseek_client": deepseek_client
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
            <h1>🏥 MediSense AI</h1>
            <p>Guided symptom intake, medical-term extraction, risk flags, and care guidance in one clinical-style workflow.</p>
            <div class="hero-pill-row">
                <span class="hero-pill">📋 Guided symptom list</span>
                <span class="hero-pill">🔍 Medical aliases</span>
                <span class="hero-pill">⚠️ Emergency detection</span>
                <span class="hero-pill">👨‍⚕️ Specialist guidance</span>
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


def render_system_status(modules: Dict[str, Any]) -> None:
    """Render compact system status and safety information."""
    with st.expander("System status and safety note", expanded=False):
        status_cols = st.columns(2)
        with status_cols[0]:
            st.markdown("**NLP Backend**")
            st.write(modules["extractor"].backend_name)
            st.caption(f"Model: {modules['extractor'].model_name}")
        with status_cols[1]:
            st.markdown("**DeepSeek Triage**")
            st.write("Configured" if modules["deepseek_client"].is_configured else "Not configured")
            st.caption(f"Model: {modules['deepseek_client'].model}")
        st.markdown(MEDICAL_DISCLAIMER)


def render_chat_bubble(role: str, content: str) -> None:
    """Render a lightweight chat bubble."""
    safe_role = "user" if role == "user" else "assistant"
    safe_content = html.escape(content).replace("\n", "<br>")
    st.markdown(
        f"""
        <div class="chat-row {safe_role}">
            <div class="chat-bubble {safe_role}">{safe_content}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def symptom_category_key(category: str) -> str:
    """Build a stable Streamlit key for a symptom category."""
    safe_category = category.lower().replace(" ", "_").replace(",", "").replace("&", "and")
    return f"symptom_category_{safe_category}"


def clear_symptom_intake() -> None:
    """Clear guided symptom intake widget values."""
    st.session_state.other_symptoms = ""
    st.session_state.symptom_temperature = ""
    for category in get_symptom_categories():
        st.session_state[symptom_category_key(category)] = []


def render_quick_case_buttons() -> None:
    """Render preset symptom examples."""
    st.markdown("<div class='section-title'>⚡ Quick Examples</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>Load a sample into Other symptoms.</div>", unsafe_allow_html=True)

    samples = {
        "🤒 Fever": "I have high fever around 103 F, chills, headache, and muscle pain.",
        "💨 Breathing": "I have chest tightness, wheezing, cough, and shortness of breath.",
        "🤢 Digestive": "I feel nausea, vomiting, abdominal cramps, and diarrhea."
    }

    cols = st.columns(len(samples))
    for idx, (label, sample_text) in enumerate(samples.items()):
        with cols[idx]:
            if st.button(label, key=f"sample_{idx}", use_container_width=True):
                st.session_state.other_symptoms = sample_text
                st.rerun()


def render_guided_symptom_selector() -> List[str]:
    """Render categorized symptom multiselects and return selected symptoms."""
    selected_symptoms: List[str] = []
    categories = get_symptom_categories()
    cols = st.columns(2)

    for idx, (category, symptoms) in enumerate(categories.items()):
        options = [format_symptom_label(symptom) for symptom in symptoms]
        label_to_symptom = dict(zip(options, symptoms))
        with cols[idx % 2]:
            with st.expander(category, expanded=idx < 2):
                selected_labels = st.multiselect(
                    f"{category} symptoms",
                    options,
                    key=symptom_category_key(category),
                    label_visibility="collapsed",
                )
                selected_symptoms.extend(label_to_symptom[label] for label in selected_labels)

    return selected_symptoms


def display_symptoms(symptoms: List[str]) -> None:
    """Display extracted symptoms."""
    if symptoms:
        st.markdown("<div class='section-title'>✅ Extracted Symptoms</div>", unsafe_allow_html=True)
        st.markdown("<div class='section-subtitle'>Selected from the list and detected from free text.</div>", unsafe_allow_html=True)
        chips = "".join(
            f"<span class='symptom-chip'>{html.escape(symptom.title())}</span>"
            for symptom in symptoms
        )
        st.markdown(chips, unsafe_allow_html=True)
    else:
        st.warning("⚠️ No symptoms detected. Please provide more detailed information.")


def display_predictions(predictions: List[Dict[str, Any]]) -> None:
    """Display disease predictions in a table format."""
    if not predictions:
        st.warning("⚠️ No diseases matched the provided symptoms.")
        return
    
    st.markdown("<div class='section-title'>📊 Top Predicted Diseases</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>Sorted by confidence score.</div>", unsafe_allow_html=True)
    st.caption("Example: If 'Influenza' shows 78.2% confidence and severity 'moderate', consider testing and consulting a GP or urgent care depending on symptoms.")
    
    table_data = []
    for i, pred in enumerate(predictions, 1):
        table_data.append({
            "Rank": i,
            "Disease": pred["disease"],
            "Confidence": f"{pred['confidence']:.1f}%",
            "Severity": pred.get("severity", "N/A").title(),
            "Matched": f"{pred['matched_symptoms']}/{pred['total_symptoms']}",
            "Matched Symptoms": ", ".join(pred.get("matched_terms", []))
        })
    
    st.table(table_data)


def display_emergency_alert(modules: Dict, symptoms: List[str]) -> bool:
    """Display emergency alert if needed."""
    detector = modules["emergency_detector"]
    
    if detector.is_emergency(symptoms):
        message = detector.get_emergency_message(symptoms)
        st.markdown(f'<div class="emergency-alert">{html.escape(message or "")}</div>', unsafe_allow_html=True)
        
        guidance = detector.get_guidance(symptoms)
        st.markdown(f'<div class="warning-alert"><strong>Guidance:</strong> {html.escape(guidance)}</div>', unsafe_allow_html=True)
        
        return True
    return False


def display_specialist_recommendation(modules: Dict, predictions: List[Dict]) -> None:
    """Display recommended specialist based on predictions."""
    recommender = modules["specialist_recommender"]
    specialist = recommender.get_top_specialist(predictions)
    
    if specialist:
        st.markdown("<div class='section-title'>👨‍⚕️ Recommended Specialist</div>", unsafe_allow_html=True)
        st.markdown(f"<div class='result-card'><strong>{html.escape(specialist)}</strong></div>", unsafe_allow_html=True)


def display_precautions(modules: Dict, predictions: List[Dict]) -> None:
    """Display precautions and care recommendations."""
    precautions_manager = modules["precautions_manager"]
    precautions = precautions_manager.get_combined_precautions(predictions)
    
    if precautions:
        st.markdown("<div class='section-title'>⚕️ Precautions & Care Recommendations</div>", unsafe_allow_html=True)
        for i, precaution in enumerate(precautions, 1):
            st.markdown(f"<div class='result-card'>{i}. {html.escape(precaution)}</div>", unsafe_allow_html=True)
    else:
        st.info("ℹ️ No specific precautions available.")


def render_encyclopedia_tab(modules: Dict) -> None:
    """Render medical encyclopedia tab."""
    st.markdown("<div class='section-title'>📚 Medical Encyclopedia</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>Search for diseases, symptoms, medications, and first aid information.</div>", unsafe_allow_html=True)
    
    encyclopedia = modules["encyclopedia"]
    
    st.markdown("**🔍 How to use:** Type a disease, symptom, medication, or first-aid topic. Example: 'diabetes', 'shortness of breath', 'paracetamol'.")
    st.markdown("")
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
                st.markdown(f"### 🚑 {result.get('condition', 'First Aid')}")
                if result.get('steps'):
                    st.markdown("**Steps:**")
                    for i, step in enumerate(result.get('steps', []), 1):
                        st.markdown(f"{i}. {step}")
            else:
                st.warning("⚠️ First aid info not found.")
    else:
        st.info("📝 Enter a search query to find medical information.")


def render_hospital_finder_tab(modules: Dict) -> None:
    """Render hospital finder tab (Mysuru area only)."""
    st.markdown("<div class='section-title'>🏥 Hospital Finder - Mysuru Area</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>Find hospitals and medical facilities in Mysuru.</div>", unsafe_allow_html=True)
    
    hospital_finder = modules["hospital_finder"]
    
    st.markdown("**💡 Tip:** Use 'Emergency Services' to quickly list 24/7 hospitals. Example: select 'Specialty' then 'Cardiology' to find heart care centers.")
    search_type = st.selectbox("Search by:", ["Specialty", "Category", "All Hospitals", "Emergency Services"], key="hosp_search_type")
    
    if search_type == "Specialty":
        specialties = hospital_finder.get_all_specialties()
        selected_specialty = st.selectbox("Select specialty:", specialties, key="hosp_specialty")
        hospitals = hospital_finder.search_by_specialty(selected_specialty)
        
        if hospitals:
            st.markdown(f"### 🏥 {len(hospitals)} hospital(s) offering {selected_specialty}")
            for hospital in hospitals:
                with st.expander(f"{hospital.get('name')} ({hospital.get('category')})"):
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
            st.markdown(f"### 🏥 {category} Hospitals ({len(hospitals)} found)")
            for hospital in hospitals:
                with st.expander(f"{hospital.get('name')}"):
                    st.markdown(f"**Specialties:** {', '.join(hospital.get('specialties', []))}")
                    st.markdown(f"**Phone:** {hospital.get('phone')}")
                    st.markdown(f"**Address:** {hospital.get('address')}")
        else:
            st.warning("No hospitals found.")
    
    elif search_type == "All Hospitals":
        hospitals = hospital_finder.get_all_hospitals()
        st.markdown(f"### 🏥 All Hospitals in Mysuru ({len(hospitals)} found)")
        for hospital in hospitals:
            with st.expander(f"{hospital.get('name')} - {hospital.get('category')}"):
                st.markdown(f"**Specialties:** {', '.join(hospital.get('specialties', []))}")
                st.markdown(f"**Phone:** {hospital.get('phone')}")
                st.markdown(f"**Address:** {hospital.get('address')}")
    
    elif search_type == "Emergency Services":
        hospitals = hospital_finder.get_emergency_hospitals()
        st.markdown(f"### 🚑 24/7 Emergency Services ({len(hospitals)} found)")
        for hospital in hospitals:
            with st.expander(f"{hospital.get('name')} - {hospital.get('category')}"):
                st.markdown(f"**Phone:** {hospital.get('phone')}")
                st.markdown(f"**Address:** {hospital.get('address')}")
                st.markdown(f"**ICU Beds:** {hospital.get('icu_beds')}")


def render_lab_reference_tab(modules: Dict) -> None:
    """Render lab test reference tab."""
    st.markdown("<div class='section-title'>🔬 Lab Test Reference</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>Lab test ranges, interpretations, and guidelines.</div>", unsafe_allow_html=True)
    
    lab_reference = modules["lab_reference"]
    
    st.markdown("**📋 Example:** Select 'Complete Blood Count (CBC)' to see normal ranges and interpretation. Use this to understand common tests before visiting a lab.")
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
    
    st.markdown("**🍽️ Quick example:** Select 'Type 2 Diabetes' to view foods to eat/avoid and meal planning tips.")
    conditions = nutrition_guide.get_all_conditions()
    selected_condition = st.selectbox("Select a condition:", conditions, key="nutrition_condition")
    
    if selected_condition:
        nutrition = nutrition_guide.get_nutrition_for_condition(selected_condition)
        
        if nutrition:
            st.markdown(f"### {nutrition.get('name')}")
            st.markdown(f"**Description:** {nutrition.get('description', 'N/A')}")
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### Foods to Eat")
                foods_to_eat = nutrition.get('foods_to_eat', [])
                for food in foods_to_eat:
                    st.markdown(f"- {food}")
            
            with col2:
                st.markdown("#### Foods to Avoid")
                foods_to_avoid = nutrition.get('foods_to_avoid', [])
                for food in foods_to_avoid:
                    st.markdown(f"- {food}")
            
            st.markdown("#### Meal Planning Tips")
            tips = nutrition.get('meal_plan_tips', [])
            for tip in tips:
                st.markdown(f"- {tip}")


def render_about_tab() -> None:
    """Render about tab."""
    st.markdown("<div class='section-title'>ℹ️ About MediSense AI</div>", unsafe_allow_html=True)
    
    st.markdown("""
    ### 🏥 Comprehensive Healthcare Platform
    
    **MediSense AI** provides:
    
    - **🤖 AI Symptom Analysis** - Smart symptom extraction and disease prediction
    - **📚 Medical Encyclopedia** - Searchable medical information database
    - **🏨 Hospital Finder** - Locate hospitals in Mysuru by specialty
    - **🔬 Lab Reference** - Lab test ranges and interpretations
    - **🥗 Nutrition Guide** - Personalized dietary recommendations
    - **⚠️ Emergency Detection** - Identifies critical symptoms
    
    ### 💻 Technologies
    
    - **Python 3.12+** - Core runtime
    - **Streamlit** - Web framework
    - **spaCy & Transformers** - NLP engine
    - **Plotly** - Data visualization
    - **JSON** - Data storage
    
    ### ⚠️ Disclaimer
    """)
    
    st.markdown(MEDICAL_DISCLAIMER)
    
    st.markdown("""
    ---
    **Version:** 2.0.0 | **Status:** ✅ Production Ready
    """)

def render_user_guide_tab(modules: Dict) -> None:
    """Render the user guide tab describing inputs, outputs, and examples for every tab."""
    st.markdown("<div class='section-title'>📖 User Guide</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>How to use each tab, accepted inputs, and example workflows.</div>", unsafe_allow_html=True)

    # Chatbot / Symptom Analysis
    st.markdown("**💬 Chatbot (Symptom Analysis)**")
    st.markdown("- Input: Select symptoms from categorized lists, then add free-text symptoms when needed.")
    st.markdown("- Example: Choose 'High Fever (hyperpyrexia)' and type '103 F for 2 days with body pain'.")
    st.markdown("- Output: Detected symptoms, predicted conditions (with confidence), emergency alerts, specialist recommendation.")

    # Encyclopedia
    st.markdown("**📚 Medical Encyclopedia**")
    st.markdown("- Input: Single-word or short phrase (disease, symptom, medication, or first-aid topic).")
    st.markdown("- Example queries: 'asthma', 'shortness of breath', 'ibuprofen', 'burn first aid'")
    st.markdown("- Output: Definitions, symptoms, treatments, prevention, and stepwise first-aid instructions.")

    # Hospital Finder
    st.markdown("**🏨 Hospital Finder (Mysuru)**")
    st.markdown("- Input: Choose 'Specialty' or 'Category' from dropdowns; 'Emergency Services' lists 24/7 hospitals.")
    st.markdown("- Example: Select 'Specialty' then 'Pediatrics' to find children's hospitals and contact details.")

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
    st.markdown("💡 **Tip:** Paste a sample symptom description into the Chatbot tab and press 'Analyze Symptoms' to try a full workflow.")
 
def render_footer() -> None:
    """Render a small footer at the bottom of the app."""
    st.markdown(
        "<div class='footer'>✨ Built by Manoj SM • MediSense AI v1.0</div>",
        unsafe_allow_html=True,
    )

def main():
    """Main Streamlit application with 7-tab interface (includes User Guide)."""
    
    # Initialize modules
    modules = initialize_modules()
    
    # Hero section
    render_hero()
    render_system_status(modules)
    
    # Main tabs
    tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
        "💬 Chatbot",
        "📚 Encyclopedia",
        "🏨 Hospital Finder",
        "🔬 Lab Reference",
        "🥗 Nutrition",
        "📘 User Guide",
        "ℹ️ About"
    ])
    
    # Tab 1: Chatbot
    with tab1:
        st.markdown("<div class='section-title'>💬 Guided Symptom Chatbot</div>", unsafe_allow_html=True)
        st.markdown("<div class='section-subtitle'>Select symptoms from the medical list, then add anything not listed in your own words.</div>", unsafe_allow_html=True)
        render_chat_bubble(
            "assistant",
            "👋 Start by selecting the symptoms you have. If your symptom is not in the list, type it under Other symptoms.",
        )
        render_quick_case_buttons()

        selected_symptoms = render_guided_symptom_selector()

        st.markdown("<div class='section-title'>📝 Other Symptoms</div>", unsafe_allow_html=True)
        st.markdown("<div class='section-subtitle'>Use this for symptoms not listed above, duration, temperature, or context.</div>", unsafe_allow_html=True)

        if "other_symptoms" not in st.session_state:
            st.session_state.other_symptoms = ""

        other_symptoms = st.text_area(
            "Other symptoms",
            height=120,
            placeholder="Example: high fever 103 F for 2 days, severe headache, dyspnea, myalgia...",
            label_visibility="collapsed",
            key="other_symptoms"
        )

        detail_cols = st.columns([1, 1, 1])
        with detail_cols[0]:
            duration = st.selectbox(
                "⏱️ Duration",
                ["Less than 24 hours", "1-3 days", "4-7 days", "More than 1 week", "More than 1 month"],
                key="symptom_duration",
            )
        with detail_cols[1]:
            severity = st.select_slider(
                "📊 How severe?",
                options=["Mild", "Moderate", "Severe"],
                value="Moderate",
                key="symptom_severity",
            )
        with detail_cols[2]:
            temperature = st.text_input(
                "🌡️ Temperature",
                placeholder="Example: 103 F or 39.5 C",
                key="symptom_temperature",
            )

        use_deepseek = st.checkbox(
            "🤖 Generate DeepSeek AI response (if configured)",
            value=modules["deepseek_client"].is_configured,
            key="use_deepseek_triage",
        )

        col1, col2 = st.columns([1.2, 1])
        with col1:
            analyze_button = st.button("🔍 Analyze Symptoms", use_container_width=True)
        with col2:
            st.button("🗑️ Clear", use_container_width=True, on_click=clear_symptom_intake)

        combined_text = " ".join(
            part for part in [other_symptoms, f"temperature {temperature}" if temperature else ""]
            if part
        )
        has_input = bool(selected_symptoms or combined_text.strip())

        if analyze_button and has_input:
            extractor = modules["extractor"]
            preprocessed_text = extractor.preprocess_text(combined_text)
            detected_from_text = extractor.extract_symptoms(preprocessed_text)
            symptoms = canonicalize_symptoms([*selected_symptoms, *detected_from_text])
            
            if not symptoms:
                st.error("❌ No symptoms detected. Please select from the list or describe the symptom more clearly.")
            else:
                engine = modules["engine"]
                predictions = engine.predict_diseases(symptoms)

                emergency_detected = display_emergency_alert(modules, symptoms)
                emergency_level = modules["emergency_detector"].get_emergency_level(symptoms)
                top_confidence = predictions[0]["confidence"] if predictions else 0

                summary_cols = st.columns(3)
                with summary_cols[0]:
                    render_metric("Symptoms 📋", str(len(symptoms)), "Detected")
                with summary_cols[1]:
                    render_metric("Top confidence 🎯", f"{top_confidence:.1f}%", "Best match")
                with summary_cols[2]:
                    render_metric("Emergency ⚠️", "Yes" if emergency_detected else "No", "Alert status")

                inner_tabs = st.tabs(["📋 Summary", "📊 Predictions", "🏥 Care Plan"])

                with inner_tabs[0]:
                    render_chat_bubble(
                        "user",
                        f"Selected: {', '.join(symptoms)}. Duration: {duration}. Severity: {severity}.",
                    )
                    render_chat_bubble(
                        "assistant",
                        "✓ I extracted the symptoms below and checked them against the medical rules, emergency list, and condition database.",
                    )
                    display_symptoms(symptoms)
                    if predictions:
                        st.markdown("<div class='section-title'>🎯 Top Match</div>", unsafe_allow_html=True)
                        st.markdown(
                            f"<div class='result-card'><strong>{html.escape(predictions[0]['disease'])}</strong> ({predictions[0]['confidence']:.1f}%)</div>",
                            unsafe_allow_html=True,
                        )

                    if use_deepseek:
                        client = modules["deepseek_client"]
                        if client.is_configured:
                            with st.spinner("🤖 Generating DeepSeek AI response..."):
                                ai_response = client.generate_triage_response(
                                    symptoms=symptoms,
                                    predictions=predictions,
                                    emergency_level=emergency_level,
                                    severity=severity,
                                    duration=duration,
                                    extra_context=other_symptoms,
                                )
                            if ai_response["content"]:
                                st.markdown("<div class='section-title'>🤖 AI Triage Response</div>", unsafe_allow_html=True)
                                render_chat_bubble("assistant", ai_response["content"])
                                st.caption(f"Generated with DeepSeek model: {ai_response['model']}")
                            else:
                                st.warning("⚠️ " + ai_response["error"])
                        else:
                            st.info("ℹ️ DeepSeek is ready in the code. Add DEEPSEEK_API_KEY to a local .env file or deployment secret to enable AI triage.")

                with inner_tabs[1]:
                    if predictions:
                        display_predictions(predictions)
                        st.plotly_chart(create_confidence_chart(predictions), use_container_width=True)
                    else:
                        st.warning("⚠️ No diseases matched.")

                with inner_tabs[2]:
                    if predictions:
                        display_specialist_recommendation(modules, predictions)
                        display_precautions(modules, predictions)
                    else:
                        st.info("ℹ️ No care plan available.")

                st.markdown("<div class='result-card'><strong>⚕️ For accurate diagnosis:</strong> Always consult a qualified healthcare professional in person.</div>", unsafe_allow_html=True)
        
        elif analyze_button and not has_input:
            st.warning("⚠️ Please select symptoms or type your symptoms in Other symptoms.")
    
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
