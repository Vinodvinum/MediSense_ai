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
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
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
        title="Disease Confidence Scores",
        xaxis_title="Disease",
        yaxis_title="Confidence (%)",
        height=400,
        showlegend=False,
        yaxis=dict(range=[0, 100])
    )
    
    return fig


def display_symptoms(symptoms: List[str]) -> None:
    """Display extracted symptoms."""
    if symptoms:
        st.write("**Extracted Symptoms:**")
        cols = st.columns(len(symptoms) if len(symptoms) <= 5 else 5)
        for i, symptom in enumerate(symptoms[:5]):
            with cols[i % 5]:
                st.info(f"🔹 {symptom}")
        
        if len(symptoms) > 5:
            st.write(f"... and {len(symptoms) - 5} more symptoms")
    else:
        st.warning("No symptoms detected. Please provide more detailed symptom information.")


def display_predictions(predictions: List[Dict[str, Any]]) -> None:
    """Display disease predictions in a table format."""
    if not predictions:
        st.warning("No diseases matched the provided symptoms.")
        return
    
    st.write("**Top Predicted Diseases:**")
    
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
        st.markdown("**Recommended Specialist:**")
        st.info(f"👨‍⚕️ **{specialist}**")


def display_precautions(modules: Dict, predictions: List[Dict]) -> None:
    """Display precautions and care recommendations."""
    precautions_manager = modules["precautions_manager"]
    precautions = precautions_manager.get_combined_precautions(predictions)
    
    if precautions:
        st.markdown("**Precautions & Care Recommendations:**")
        for i, precaution in enumerate(precautions, 1):
            st.write(f"{i}. {precaution}")
    else:
        st.info("No specific precautions available for these conditions.")


def main():
    """Main Streamlit application."""
    
    # Sidebar
    with st.sidebar:
        st.title(SIDEBAR_TITLE)
        st.markdown("---")
        st.markdown(MEDICAL_DISCLAIMER)
        st.markdown("---")
        st.markdown("### 📱 How to Use:")
        st.markdown("""
        1. Enter your symptoms in natural language
        2. Click 'Analyze Symptoms'
        3. Review predictions and recommendations
        4. Consult a healthcare professional
        """)
    
    # Main content
    st.markdown(f'<h1 class="main-header">{APP_TITLE}</h1>', unsafe_allow_html=True)
    
    # Initialize modules
    modules = initialize_modules()
    
    # Input section
    st.markdown("### 🔍 Symptom Analysis")
    st.markdown("Describe your symptoms in detail (e.g., 'I have fever, headache, and body pain')")
    
    user_input = st.text_area(
        "Enter your symptoms:",
        height=120,
        placeholder="Type your symptoms here...",
        label_visibility="collapsed"
    )
    
    # Analysis button
    col1, col2, col3 = st.columns([1, 1, 2])
    
    with col1:
        analyze_button = st.button("🔬 Analyze Symptoms", use_container_width=True)
    
    with col2:
        clear_button = st.button("🔄 Clear", use_container_width=True)
    
    if clear_button:
        st.rerun()
    
    # Process input
    if analyze_button and user_input.strip():
        # Extract symptoms
        extractor = modules["extractor"]
        preprocessed_text = extractor.preprocess_text(user_input)
        symptoms = extractor.extract_symptoms(preprocessed_text)
        
        if not symptoms:
            st.error("❌ Unable to detect any symptoms. Please provide more specific symptom descriptions.")
        else:
            # Display extracted symptoms
            st.markdown("---")
            display_symptoms(symptoms)
            
            # Predict diseases
            engine = modules["engine"]
            predictions = engine.predict_diseases(symptoms)
            
            if predictions:
                st.markdown("---")
                
                # Check for emergency
                is_emergency = display_emergency_alert(modules, symptoms)
                
                # Display predictions
                st.markdown("---")
                display_predictions(predictions)
                
                # Confidence chart
                st.markdown("---")
                st.plotly_chart(create_confidence_chart(predictions), use_container_width=True)
                
                # Specialist recommendation
                st.markdown("---")
                display_specialist_recommendation(modules, predictions)
                
                # Precautions
                st.markdown("---")
                display_precautions(modules, predictions)
            else:
                st.warning("❌ No matching diseases found for the provided symptoms. Please consult a healthcare professional.")
            
            # Final disclaimer
            st.markdown("---")
            st.info("""
            ℹ️ **Important Reminder:** This application provides AI-generated predictions for educational purposes only.
            Always consult with a qualified healthcare professional for accurate diagnosis and treatment.
            """)
    
    elif analyze_button and not user_input.strip():
        st.warning("⚠️ Please enter your symptoms before analyzing.")


if __name__ == "__main__":
    main()
