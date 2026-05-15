# MediSense AI - Comprehensive Healthcare Platform

[![Streamlit App](https://img.shields.io/badge/Streamlit-App-FF4B4B?logo=streamlit)](https://github.com/Vinodvinum/MediSense_ai)
[![Python 3.12+](https://img.shields.io/badge/Python-3.12%2B-blue?logo=python)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

A beautiful, AI-powered healthcare diagnosis and guidance platform with Indian classical design standards. Provides symptom analysis, medical encyclopedia, hospital finder (Mysuru), lab reference guides, and personalized nutrition recommendations.

## Features

✨ **Beautiful Classic Indian Design**
- Saffron (#FF9933), White, Green (#138808), and Gold (#D4AF37) color scheme
- Inspired by Indian heritage and cultural aesthetics
- Professional, clean UI with smooth interactions

🏥 **Comprehensive Healthcare Platform**
- **💬 AI Chatbot**: Symptom extraction and disease prediction with confidence scores
- **📚 Medical Encyclopedia**: Searchable database (diseases, symptoms, medications, first aid)
- **🏨 Hospital Finder**: Find hospitals in Mysuru by specialty or category
- **🔬 Lab Reference**: Common lab tests with normal ranges and interpretations
- **🥗 Nutrition Guide**: Personalized dietary recommendations for health conditions
- **📘 User Guide**: Step-by-step instructions for all features

🔧 **Robust Backend**
- Hybrid NLP: Transformers (medical NER) → spaCy → keyword extraction
- Advanced disease prediction engine
- Emergency symptom detection
- Specialist recommendation system
- Precautions and care guidance

## Quick Start

### Prerequisites
- Python 3.12 or higher
- Git
- Virtual environment (recommended)

### Installation (Local)

```bash
# Clone the repository
git clone https://github.com/Vinodvinum/MediSense_ai.git
cd "MediSense AI"

# Create virtual environment
python -m venv venv

# Activate (Windows)
.\venv\Scripts\activate
# Or (macOS/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run app.py
```

The app will open at `http://localhost:8501`

## Usage Guide

### 💬 Tab 1: Chatbot (Symptom Analysis)
**Input:** Describe your symptoms in detail
- Example: "I have a high fever for 2 days, sore throat and body aches"
- Be specific: include duration, severity, and location

**Output:** 
- Extracted symptoms detected by AI
- Top 5 predicted diseases with confidence scores
- Emergency alerts if critical symptoms detected
- Recommended medical specialist
- Precautions and care recommendations

**Example Workflow:**
1. Click "Quick examples" to try a sample case
2. Or type your own symptoms in the text area
3. Click "🔬 Analyze Symptoms"
4. View results in Summary, Predictions, or Care Plan tabs

---

### 📚 Tab 2: Medical Encyclopedia
**Search Categories:** Disease | Symptom | Medication | First Aid

**Input:** Single term or short phrase
- Example queries: `diabetes`, `chest pain`, `paracetamol`, `burn first aid`

**Output:**
- Disease info: description, symptoms, treatment, prevention
- Symptom details: definition, associated conditions
- Medication: dosage, uses, side effects
- First Aid: step-by-step instructions

**Example:** Search "asthma" → get symptoms, triggers, management options

---

### 🏨 Tab 3: Hospital Finder (Mysuru)
**Search Options:**
- **Specialty:** Filter hospitals by medical specialty (Cardiology, Pediatrics, etc.)
- **Category:** Government or Private hospitals
- **All Hospitals:** Complete list with details
- **Emergency Services:** 24/7 available hospitals

**Output:** Hospital name, address, phone, specialties, bed count, ICU availability, website

**Example:** Select "Specialty" → "Cardiology" to find heart hospitals with contact info

---

### 🔬 Tab 4: Lab Reference
**Input:** Select from dropdown of common lab tests

**Available Tests:**
- Complete Blood Count (CBC)
- Blood Glucose (Fasting)
- Lipid Panel
- Thyroid Function Tests (TSH, T3, T4)
- Liver Function Tests
- Kidney Function Tests (Creatinine, BUN)
- And more...

**Output:** 
- Test description
- Normal range
- Unit of measurement
- Preparation instructions
- Interpretation (Low/Normal/High meanings)

**Example:** Select "Lipid Panel" → see cholesterol ranges and heart health implications

---

### 🥗 Tab 5: Nutrition Guide
**Input:** Select a health condition

**Supported Conditions:**
- Type 2 Diabetes
- Hypertension (High Blood Pressure)
- Heart Disease
- Obesity/Weight Loss
- Anemia
- And more...

**Output:**
- Condition overview
- ✓ Foods to eat (recommended)
- ✗ Foods to avoid
- 🍽️ Meal planning tips

**Example:** Select "Diabetes" → get fiber-rich foods and carb guidelines

---

### 📘 Tab 6: User Guide
Complete instructions and examples for all features (in-app)

---

### ℹ️ Tab 7: About
App information, technology stack, and medical disclaimer

## Deployment on Streamlit Cloud

### Step-by-Step Guide

1. **Push to GitHub** (Already Done ✓)
   ```bash
   git push origin main
   ```

2. **Go to Streamlit Cloud**
   - Visit https://share.streamlit.io
   - Sign in with GitHub account

3. **Deploy App**
   - Click "New app"
   - Select GitHub repo: `Vinodvinum/MediSense_ai`
   - Choose branch: `main`
   - Set main file path: `app.py`
   - Click "Deploy"

4. **Configure Secrets (Optional)**
   - If using Hugging Face API, add token in Advanced settings
   - Settings → Secrets → Add `HUGGING_FACE_API_KEY`

5. **Share Your App**
   - Public URL: `https://share.streamlit.io/Vinodvinum/MediSense_ai`

### Important Notes for Deployment

⚠️ **Large Models:**
- The app supports Hugging Face biomedical NER model (optional)
- Falls back to spaCy, then keyword extraction if unavailable
- Streamlit Cloud installs from `requirements.txt` (unpinned for latest versions)

💾 **Data Files:**
- Hospital data limited to Mysuru area (`data/hospitals.json`)
- Medical reference data in JSON format (`data/encyclopedia.json`, `data/lab_tests.json`, `data/nutrition.json`)
- All data is local—no external API calls required

🔒 **Medical Disclaimer:**
- App provides educational information only
- Not a substitute for professional medical advice
- Always consult healthcare professionals for diagnosis

## Architecture

```
MediSense AI/
├── app.py                    # Main Streamlit app (7-tab interface)
├── requirements.txt          # Python dependencies
├── data/
│   ├── encyclopedia.json     # Disease/symptom/med database
│   ├── hospitals.json        # Mysuru hospitals
│   ├── lab_tests.json        # Lab test reference
│   └── nutrition.json        # Nutrition recommendations
├── src/
│   ├── config.py            # Global configuration
│   ├── nlp_extractor.py      # Symptom extraction (transformers/spaCy fallback)
│   ├── disease_engine.py     # Disease prediction logic
│   ├── emergency_detector.py # Critical symptom detection
│   ├── specialist.py         # Specialist recommendation
│   ├── precautions.py        # Care recommendations
│   ├── encyclopedia.py       # Encyclopedia search
│   ├── hospital_finder.py    # Hospital search & filtering
│   ├── lab_reference.py      # Lab test information
│   └── nutrition.py          # Nutrition guidance
├── tests/
│   ├── test_disease_engine.py
│   ├── test_nlp_extractor.py
│   └── ... (24 tests total)
└── .github/workflows/
    └── ci.yml               # GitHub Actions CI pipeline
```

## Tech Stack

- **Frontend:** Streamlit (web framework)
- **Backend:** Python 3.12+
- **NLP:** Transformers, spaCy, NLTK
- **Data:** JSON (local storage)
- **Visualization:** Plotly
- **Testing:** pytest
- **CI/CD:** GitHub Actions

## Testing

Run all tests:
```bash
python -m pytest tests/ -v
```

Expected: ✅ 24 passed

Run specific test:
```bash
python -m pytest tests/test_disease_engine.py -v
```

## Design System

### Colors (Classic Indian Heritage)
- **Saffron:** `#FF9933` - Primary brand color
- **White:** `#FFFFFF` - Cards and backgrounds  
- **Green:** `#138808` - Accents and success states
- **Gold:** `#D4AF37` - Premium highlights and borders
- **Deep Saffron:** `#E07E1C` - Hover and active states

### Typography
- **Headers:** Bold, clear readability
- **Body:** Clean sans-serif, 1rem base size
- **Labels:** Small caps for categorization

### Components
- **Cards:** White with gold borders, subtle shadows
- **Buttons:** Saffron gradient background, gold borders
- **Alerts:** Color-coded (red for emergency, amber for warning)
- **Badges:** Symptom chips in green with borders

## Troubleshooting

### App Won't Start
```bash
# Check Python version
python --version  # Should be 3.12+

# Verify dependencies
pip list | grep streamlit

# Reinstall if needed
pip install -r requirements.txt --force-reinstall
```

### Symptoms Not Detected
- Use descriptive language
- Include multiple symptoms
- Specify duration and severity
- Example: "HIGH fever 101°F for 3 days, severe sore throat"

### Hospital Finder Returns Empty
- Currently limited to Mysuru area
- Check spelling of specialty names
- Use "All Hospitals" to see available options

### Slow NLP Processing
- First load may take time (model caching)
- App falls back to faster extraction if needed
- Subsequent analyses will be faster

## Contributing

Contributions welcome! Please:
1. Fork the repository
2. Create feature branch: `git checkout -b feature/my-feature`
3. Commit changes: `git commit -m "feat: add my feature"`
4. Push and create Pull Request

## Performance Tips

- **First Load:** 30-60 seconds (model download)
- **Subsequent:** <5 seconds (cached models)
- **Hospital Search:** <1 second (local JSON)
- **Disease Prediction:** 2-3 seconds

## Medical Disclaimer

⚠️ **IMPORTANT:** This application provides educational medical information only and should NOT be used for:
- Self-diagnosis
- Emergency medical care decisions
- Replacement of professional medical advice

**Always consult qualified healthcare professionals for:**
- Medical diagnosis
- Treatment decisions
- Prescription medications
- Emergency situations

## Support & Feedback

- GitHub Issues: https://github.com/Vinodvinum/MediSense_ai/issues
- Discussions: https://github.com/Vinodvinum/MediSense_ai/discussions

## License

MIT License - See [LICENSE](LICENSE) file for details

## Version History

- **v2.0** (Current)
  - 7-tab interface with User Guide
  - Classic Indian design aesthetics
  - Improved chatbot workflow
  - Enhanced hospital finder (Mysuru)
  - Comprehensive documentation

- **v1.0**
  - Initial chatbot release
  - Disease prediction engine
  - Emergency detection

---

**Built by Manoj SM** | [GitHub](https://github.com/Vinodvinum) | [Repository](https://github.com/Vinodvinum/MediSense_ai)

**Deploy now:** https://share.streamlit.io/Vinodvinum/MediSense_ai

Last Updated: May 2026
