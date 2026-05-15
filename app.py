"""
MediSense AI - Healthcare Diagnosis Assistant
Main Streamlit application with UI and integration of all modules.
"""

import streamlit as st
import plotly.graph_objects as go
from typing import List, Dict, Any

from src.nlp_extractor import NLPExtractor
from src.disease_engine import DiseaseEngine
from src.emergency_detector import EmergencyDetector
from src.specialist import SpecialistRecommender
from src.precautions import PrecautionsManager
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

    .main-header {
        font-size: 2.5rem;
        color: #122033;
        font-weight: bold;
        text-align: center;
        margin-bottom: 1rem;
    }
    .subheader {
        font-size: 1.3rem;
        color: #2ca02c;
        font-weight: bold;
        margin-top: 1rem;
        margin-bottom: 0.5rem;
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
    .info-box {
        background-color: #e7f3fe;
        border-left: 4px solid #2196F3;
        padding: 1rem;
        margin: 1rem 0;
    }
    .disease-card {
        background-color: #f9f9f9;
        border: 1px solid #ddd;
        padding: 1rem;
        border-radius: 0.5rem;
        margin: 0.5rem 0;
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
    
    return {
        "extractor": extractor,
        "engine": engine,
        "emergency_detector": emergency_detector,
        "specialist_recommender": specialist_recommender,
        "precautions_manager": precautions_manager
    }


def create_confidence_chart(predictions: List[Dict[str, Any]]) -> go.Figure:
    """
    Create a Plotly bar chart for disease confidence scores.
    
    Args:
        predictions: List of disease predictions
        
    Returns:
        Plotly figure object
    """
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
            <p>Clinical-style symptom triage with real NLP backend support, emergency detection, and care guidance.</p>
            <div class="hero-pill-row">
                <span class="hero-pill">NLP symptom extraction</span>
                <span class="hero-pill">Disease ranking</span>
                <span class="hero-pill">Emergency detection</span>
                <span class="hero-pill">Specialist guidance</span>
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
    st.markdown("<div class='section-subtitle'>Use a sample case to see the full flow immediately.</div>", unsafe_allow_html=True)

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
        st.markdown("<div class='section-subtitle'>Detected by the active NLP backend.</div>", unsafe_allow_html=True)
        cols = st.columns(5 if len(symptoms) > 1 else 1)
        for i, symptom in enumerate(symptoms[:5]):
            with cols[i % len(cols)]:
                st.markdown(f"<div class='result-card'>🔹 {symptom}</div>", unsafe_allow_html=True)

        if len(symptoms) > 5:
            st.caption(f"And {len(symptoms) - 5} more symptom(s).")
    else:
        st.warning("No symptoms detected. Please provide more detailed symptom information.")


def display_predictions(predictions: List[Dict[str, Any]]) -> None:
    """Display disease predictions in a table format."""
    if not predictions:
        st.warning("No diseases matched the provided symptoms.")
        return
    
    st.markdown("<div class='section-title'>Top predicted diseases</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>Sorted by confidence score and symptom overlap.</div>", unsafe_allow_html=True)
    
    # Create table data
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
            "Matched Symptoms": f"{pred['matched_symptoms']}/{pred['total_symptoms']}"
        })
    
    st.table(table_data)


def display_emergency_alert(modules: Dict, symptoms: List[str]) -> bool:
    """
    Display emergency alert if needed.
    
    Args:
        modules: Dictionary of initialized modules
        symptoms: List of extracted symptoms
        
    Returns:
        True if emergency detected, False otherwise
    """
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
        st.info("No specific precautions available for these conditions.")


def main():
    """Main Streamlit application."""

    # Initialize modules once so the sidebar and main workflow share the same cached objects.
    modules = initialize_modules()
    
    # Sidebar
    with st.sidebar:
        st.markdown(f"## {SIDEBAR_TITLE}")
        st.caption("Medical triage support with a polished, guided workflow.")
        st.markdown("---")
        st.markdown("### System status")
        st.markdown(
            f"""
            <div class='result-card'>
                <strong>NLP backend</strong><br/>
                {modules['extractor'].backend_name}<br/>
                <small>Model: {modules['extractor'].model_name}</small>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.markdown("---")
        st.markdown(MEDICAL_DISCLAIMER)
        st.markdown("---")
        st.markdown("### How to use")
        st.markdown("""
        1. Enter symptoms in plain language
        2. Pick a sample case or type your own
        3. Review predicted diseases and emergency alerts
        4. Consult a healthcare professional
        """)
    
    # Main content
    render_hero()

    metric_cols = st.columns(3)
    with metric_cols[0]:
        render_metric("Supported diseases", "12", "Built-in disease knowledge base")
    with metric_cols[1]:
        render_metric("Emergency signals", "13", "Critical symptoms monitored")
    with metric_cols[2]:
        render_metric("NLP backend", modules["extractor"].backend_name, "Auto-detects available medical model")

    st.markdown("<div style='height: 0.4rem'></div>", unsafe_allow_html=True)
    
    # Input section
    st.markdown("<div class='surface-card'>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>Symptom analysis</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>Describe what you feel in natural language. The model extracts symptoms, ranks likely conditions, and surfaces urgent cases.</div>", unsafe_allow_html=True)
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
    
    # Analysis button
    col1, col2, col3 = st.columns([1.2, 1, 2])
    
    with col1:
        analyze_button = st.button("🔬 Analyze Symptoms", use_container_width=True)
    
    with col2:
        clear_button = st.button("🔄 Clear", use_container_width=True)
    
    if clear_button:
        st.session_state.symptom_input = ""
        st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)
    
    # Process input
    if analyze_button and user_input.strip():
        # Extract symptoms
        extractor = modules["extractor"]
        preprocessed_text = extractor.preprocess_text(user_input)
        symptoms = extractor.extract_symptoms(preprocessed_text)
        
        if not symptoms:
            st.error("❌ Unable to detect any symptoms. Please provide more specific symptom descriptions.")
        else:
            # Predict diseases
            engine = modules["engine"]
            predictions = engine.predict_diseases(symptoms)

            emergency_detected = display_emergency_alert(modules, symptoms)
            top_confidence = predictions[0]["confidence"] if predictions else 0

            summary_cols = st.columns(3)
            with summary_cols[0]:
                render_metric("Symptoms detected", str(len(symptoms)), "Normalized from the input text")
            with summary_cols[1]:
                render_metric("Top confidence", f"{top_confidence:.1f}%", "Best-matching disease score")
            with summary_cols[2]:
                render_metric("Emergency flag", "Yes" if emergency_detected else "No", "Immediate attention check")

            tabs = st.tabs(["Summary", "Predictions", "Care plan"])

            with tabs[0]:
                display_symptoms(symptoms)
                if predictions:
                    st.markdown("<div class='section-title'>Analysis summary</div>", unsafe_allow_html=True)
                    st.markdown(
                        f"<div class='result-card'>Top match: <strong>{predictions[0]['disease']}</strong> with <strong>{predictions[0]['confidence']:.1f}%</strong> confidence.</div>",
                        unsafe_allow_html=True,
                    )

            with tabs[1]:
                if predictions:
                    display_predictions(predictions)
                    st.plotly_chart(create_confidence_chart(predictions), use_container_width=True)
                else:
                    st.warning("❌ No matching diseases found for the provided symptoms. Please consult a healthcare professional.")

            with tabs[2]:
                if predictions:
                    display_specialist_recommendation(modules, predictions)
                    display_precautions(modules, predictions)
                else:
                    st.info("No care plan could be generated because no likely diseases were identified.")

            st.markdown("<div class='result-card'>ℹ️ <strong>Important reminder:</strong> This application provides AI-generated predictions for educational purposes only. Always consult with a qualified healthcare professional for accurate diagnosis and treatment.</div>", unsafe_allow_html=True)
    
    elif analyze_button and not user_input.strip():
        st.warning("⚠️ Please enter your symptoms before analyzing.")


if __name__ == "__main__":
    main()
