# MediSense AI

MediSense AI is a Streamlit-based healthcare assistant that performs NLP symptom extraction, disease prediction, emergency detection, and provides medical reference content.

Quick start (local):

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env
streamlit run app.py
```

For optional DeepSeek chatbot triage, put your key in the local `.env` file as `DEEPSEEK_API_KEY=...`. Do not commit real API keys.

Deploy on Streamlit Community Cloud:

1. Go to https://share.streamlit.io and sign in with GitHub.
2. Click "New app" and select this repository `Vinodvinum/MediSense_ai`.
3. Choose the `main` branch and set the main file path to `app.py`.
4. Set any required secrets (e.g., Hugging Face tokens) under "Advanced settings" if you plan to use transformer models.

The repository includes a GitHub Actions CI workflow at `.github/workflows/ci.yml` that runs tests on push and pull requests.
# MediSense AI

![MediSense AI](assets/screenshot.png)

## 🏥 Overview

**MediSense AI** is a production-quality healthcare diagnosis assistant powered by AI and natural language processing. It helps users identify potential diseases based on their symptoms, detects emergency conditions, recommends appropriate medical specialists, and provides practical precautions.

Built with **Python**, **Streamlit**, and **SpaCy NLP**, this application provides an intuitive interface for symptom analysis and disease prediction.

### ⚠️ Medical Disclaimer

This application is for **educational purposes only** and does **not** provide professional medical advice, diagnosis, or treatment. Always consult with a qualified healthcare professional for medical concerns. The predictions should not replace professional medical consultation.

---

## ✨ Features

- 🔍 **Symptom Extraction**: Natural language processing to extract symptoms from user input
- 🎯 **Disease Prediction**: AI-powered disease prediction with confidence scores
- 🚨 **Emergency Detection**: Identifies critical symptoms requiring immediate medical attention
- 👨‍⚕️ **Specialist Recommendation**: Recommends appropriate medical specialists based on predictions
- 💊 **Precautions & Care**: Provides practical care recommendations and precautions
- 📊 **Visual Analytics**: Interactive charts and tables for easy understanding
- 🎨 **Clean UI**: User-friendly Streamlit interface with professional design

---

## 🏗️ Architecture

```
┌──────────────────────────────┐
│      Streamlit Frontend      │
│ (Text input, Charts, Tables) │
└──────────────┬───────────────┘
               │
               ▼
┌──────────────────────────────┐
│      NLP Extractor           │
│ (spaCy-based symptom parsing)│
└──────────────┬───────────────┘
               │
               ▼
┌──────────────────────────────┐
│    Disease Prediction        │
│    (Confidence scoring)      │
└──────┬───────────────────────┘
       │
   ┌───┴────────────────────┐
   ▼                        ▼
┌─────────────┐    ┌──────────────────┐
│ Emergency   │    │ Specialist       │
│ Detector    │    │ Recommender      │
└──────┬──────┘    └────────┬─────────┘
       │                    │
       └──────┬─────────────┘
              ▼
┌──────────────────────────────┐
│   Precautions Manager        │
│   (Care recommendations)     │
└──────────────┬───────────────┘
               │
               ▼
┌──────────────────────────────┐
│    Response Formatter        │
│    (Results + Visualizations)│
└──────────────────────────────┘
```

---

## 📁 Project Structure

```
medisense-ai/
│
├── app.py                        # Main Streamlit application
├── requirements.txt              # Python dependencies
├── README.md                     # This file
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── config.py                # Constants and configuration
│   ├── nlp_extractor.py         # Symptom extraction using spaCy
│   ├── disease_engine.py        # Disease prediction logic
│   ├── emergency_detector.py    # Emergency symptom detection
│   ├── specialist.py            # Specialist recommendation
│   ├── precautions.py           # Care recommendations
│   └── utils.py                 # Utility functions
│
├── data/
│   ├── disease_db.json          # Disease-to-symptom mapping
│   ├── specialists.json         # Disease-to-specialist mapping
│   └── precautions.json         # Disease-to-precautions mapping
│
├── assets/
│   └── screenshot.png           # Screenshot for README
│
└── tests/
    ├── test_disease_engine.py   # Disease engine unit tests
    └── test_nlp_extractor.py    # NLP extractor unit tests
```

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip (Python package manager)
- Virtual environment (recommended)

### Installation

1. **Clone the repository** (or extract the project files):
```bash
cd medisense-ai
```

2. **Create a virtual environment**:
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python -m venv venv
source venv/bin/activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Download spaCy model**:
```bash
python -m spacy download en_core_web_sm
```

5. **Run the application**:
```bash
streamlit run app.py
```

The application will open in your default browser at `http://localhost:8501`

---

## 📖 Usage

### Step-by-Step Guide

1. **Enter Symptoms**: Type your symptoms in the text area using natural language
   - Example: "I have fever, headache, and body pain for the last 2 days"

2. **Analyze**: Click the "Analyze Symptoms" button

3. **Review Results**:
   - **Extracted Symptoms**: Shows the symptoms detected by the NLP system
   - **Predicted Diseases**: Top 5 diseases with confidence scores
   - **Confidence Chart**: Visual representation of disease confidence scores
   - **Emergency Alert**: If critical symptoms are detected
   - **Specialist Recommendation**: Suggested medical specialist to consult
   - **Precautions**: Practical care recommendations

4. **Consult Healthcare Professional**: Always seek professional medical advice

### Example Input/Output

**Input:**
```
I have a high fever of 101°F, constant cough, severe headache, and body aches. 
I've been feeling very tired and have chills.
```

**Output:**
```
Extracted Symptoms:
fever, cough, headache, body pain, fatigue, chills

Top Predicted Diseases:
1. Flu - 85%
2. COVID-19 - 70%
3. Common Cold - 60%
4. Bronchitis - 45%
5. Pneumonia - 40%

Recommended Specialist:
General Physician

Precautions:
1. Drink plenty of fluids
2. Get adequate rest
3. Monitor your fever
4. Use fever-reducing medication if recommended
5. Avoid close contact with others
```

---

## 🧠 Core Modules

### NLP Extractor (`nlp_extractor.py`)

Extracts medical symptoms from natural language input using spaCy.

**Features:**
- Keyword-based symptom detection
- Named Entity Recognition (NER) support
- Preprocessing and normalization
- Fallback mechanisms for robustness

**Usage:**
```python
from src.nlp_extractor import NLPExtractor

extractor = NLPExtractor(use_medical_model=False)
text = "I have fever and headache"
symptoms = extractor.extract_symptoms(text)
print(symptoms)  # ['fever', 'headache']
```

### Disease Engine (`disease_engine.py`)

Predicts diseases based on symptom matching and confidence scoring.

**Algorithm:**
```
confidence_score = (matched_symptoms / total_disease_symptoms) * 100
```

**Usage:**
```python
from src.disease_engine import DiseaseEngine

engine = DiseaseEngine()
symptoms = ['fever', 'cough', 'headache']
predictions = engine.predict_diseases(symptoms, top_n=5)
```

### Emergency Detector (`emergency_detector.py`)

Identifies critical symptoms requiring immediate medical attention.

**Critical Symptoms:**
- Chest pain
- Shortness of breath
- Severe bleeding
- Unconsciousness
- Fainting
- Severe dehydration

**Usage:**
```python
from src.emergency_detector import EmergencyDetector

detector = EmergencyDetector()
is_emergency = detector.is_emergency(['chest pain', 'shortness of breath'])
message = detector.get_emergency_message(['chest pain'])
```

### Specialist Recommender (`specialist.py`)

Recommends appropriate medical specialists based on disease predictions.

**Usage:**
```python
from src.specialist import SpecialistRecommender

recommender = SpecialistRecommender()
specialist = recommender.get_specialist('Flu')
print(specialist)  # General Physician
```

### Precautions Manager (`precautions.py`)

Provides practical care recommendations and precautions.

**Usage:**
```python
from src.precautions import PrecautionsManager

precautions_mgr = PrecautionsManager()
precautions = precautions_mgr.get_precautions('Flu')
```

---

## 🧪 Testing

Run unit tests to verify the application:

```bash
# Run all tests
pytest tests/

# Run specific test file
pytest tests/test_disease_engine.py -v

# Run with coverage
pytest tests/ --cov=src
```

### Test Coverage

- **NLP Extractor**: Symptom extraction, preprocessing, case sensitivity
- **Disease Engine**: Disease prediction, scoring, sorting, database loading
- **Emergency Detection**: Critical symptom detection
- **Specialist Recommendation**: Specialist mapping
- **Precautions Manager**: Care recommendations

---

## 📊 Database Files

### disease_db.json

Maps diseases to their symptoms and severity levels:

```json
{
  "Flu": {
    "symptoms": ["fever", "cough", "headache", "body pain", "fatigue", "chills"],
    "severity": "moderate"
  },
  ...
}
```

### specialists.json

Maps diseases to recommended specialists:

```json
{
  "Flu": "General Physician",
  "Migraine": "Neurologist",
  "COVID-19": "Pulmonologist",
  ...
}
```

### precautions.json

Maps diseases to care recommendations:

```json
{
  "Flu": [
    "Drink plenty of fluids",
    "Get adequate rest",
    "Monitor your fever",
    ...
  ],
  ...
}
```

---

## 🔧 Configuration

Edit `src/config.py` to customize:

- **Emergency symptoms** list
- **Confidence thresholds**
- **Number of top diseases** to display
- **NLP model selection**
- **UI text and titles**

---

## 🎯 Disease Coverage

The system currently covers the following diseases:

- ✅ Flu
- ✅ Common Cold
- ✅ COVID-19
- ✅ Dengue
- ✅ Migraine
- ✅ Bronchitis
- ✅ Pneumonia
- ✅ Allergies
- ✅ Asthma
- ✅ Gastroenteritis
- ✅ Hypertension
- ✅ Diabetes

---

## 🚀 Future Enhancements

- [ ] Integration with medical knowledge bases (UMLS, SNOMED)
- [ ] Machine learning model for improved predictions
- [ ] Medical report OCR capability
- [ ] Voice input support
- [ ] Multilingual support (Spanish, Hindi, Mandarin, etc.)
- [ ] Wearable device integration
- [ ] User history and trends tracking
- [ ] API endpoint for mobile apps
- [ ] Cloud deployment (AWS, GCP, Azure)
- [ ] Advanced NER with medical-specific models (BioBERT, SciBERT)

---

## 📚 Advanced NLP Options

### Option 1: Basic spaCy (Default)
```bash
python -m spacy download en_core_web_sm
```

### Option 2: Medical NER Models
```bash
# BioBERT model (if available)
pip install transformers
```

### Option 3: HuggingFace Medical Models
```bash
pip install huggingface-hub
# Download medical NER model from HuggingFace Hub
```

To use medical NER, set in `src/config.py`:
```python
USE_MEDICAL_NER = True
```

---

## 🔐 Security & Privacy

- **Local Processing**: All analysis is performed locally; no data is sent to external servers
- **No Data Storage**: User inputs are not permanently stored
- **HIPAA-Like Practices**: Follows privacy-first design principles
- **No Medical Records**: Application doesn't store or access actual medical records

---

## 📝 License

This project is available for educational purposes. Please respect the medical disclaimer and use responsibly.

---

## 👥 Contributing

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch
3. Add tests for new functionality
4. Submit a pull request

---

## ❓ FAQ

**Q: Is this app a substitute for professional medical advice?**
A: No. This is an educational tool only. Always consult with a healthcare professional for medical concerns.

**Q: What happens to my health data?**
A: Your data is processed locally and is never stored or transmitted to external servers.

**Q: Can I use this for commercial purposes?**
A: For commercial use, additional licensing and medical regulations compliance may be required.

**Q: How accurate are the predictions?**
A: The predictions are based on symptom matching and should not be considered definitive. Professional medical diagnosis is required.

**Q: Can I add more diseases to the database?**
A: Yes! Edit the `data/disease_db.json`, `data/specialists.json`, and `data/precautions.json` files to add new diseases.

---

## 📧 Contact & Support

For questions, issues, or suggestions:
- Open an issue on GitHub
- Contact the development team

---

## 🎓 Educational Value

This project demonstrates:

- 🐍 Python best practices (type hints, docstrings, error handling)
- 📊 Data processing and manipulation
- 🤖 Natural Language Processing (NLP) concepts
- 🎯 Software architecture and modular design
- 🧪 Unit testing and test-driven development
- 🎨 UI/UX with Streamlit
- 📈 Data visualization with Plotly
- 🗂️ JSON data management

---

## 📈 Performance Tips

- **Cold Start**: First run may take time downloading spaCy models
- **Caching**: Streamlit caches models for faster subsequent runs
- **Optimization**: Symptoms are extracted from user input in real-time

---

## 🌟 Credits

Built with:
- [Streamlit](https://streamlit.io/) - Web app framework
- [spaCy](https://spacy.io/) - NLP library
- [Plotly](https://plotly.com/) - Visualization library
- [Python](https://www.python.org/) - Programming language

---

**Made with ❤️ for healthcare education**

---

**Last Updated**: 2024
**Version**: 1.0.0
