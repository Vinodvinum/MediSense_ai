# MediSense AI - Setup & Installation Guide

## Quick Start (5 Minutes)

### Step 1: Navigate to Project Directory
```bash
cd "e:\vin\NLP\MediSense AI"
```

### Step 2: Create Virtual Environment
```bash
python -m venv venv
```

### Step 3: Activate Virtual Environment

**Windows (PowerShell):**
```powershell
.\venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**
```cmd
venv\Scripts\activate.bat
```

**macOS/Linux:**
```bash
source venv/bin/activate
```

### Step 4: Install Dependencies
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Step 5: Download spaCy Model
```bash
python -m spacy download en_core_web_sm
```

### Step 6: Run the Application
```bash
streamlit run app.py
```

The app will open at `http://localhost:8501`

---

## Detailed Installation Guide

### Prerequisites
- Python 3.8 or higher
- pip (included with Python)
- 2GB free disk space
- Internet connection

### Troubleshooting

#### Issue: Permission Denied or Access Denied

**Solution 1: Use a different directory**
```bash
cd C:\Users\YourUsername\Documents
# Then clone or copy the project there
```

**Solution 2: Run as Administrator**
- Open PowerShell as Administrator
- Run the setup commands

**Solution 3: Clean installation**
```bash
# Remove old venv
rmdir /s /q venv
# Create fresh venv
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install --upgrade pip
pip install -r requirements.txt --no-cache-dir
```

#### Issue: spaCy Model Won't Download

**Solution:**
```bash
# Try with verbose output
python -m spacy download en_core_web_sm -v

# If that fails, install manually
pip install https://github.com/explosion/spacy-models/releases/download/en_core_web_sm-3.8.0/en_core_web_sm-3.8.0-py3-none-any.whl
```

#### Issue: Streamlit Port Already in Use

**Solution:**
```bash
# Run on different port
streamlit run app.py --server.port 8502
```

---

## Project Structure

```
medisense-ai/
├── app.py                    # Main Streamlit application
├── requirements.txt          # Python dependencies
├── README.md                 # Full documentation
├── SETUP_GUIDE.md           # This file
├── .gitignore
│
├── src/                     # Core modules
│   ├── __init__.py
│   ├── config.py            # Configuration
│   ├── nlp_extractor.py     # NLP/symptom extraction
│   ├── disease_engine.py    # Disease prediction
│   ├── emergency_detector.py # Emergency detection
│   ├── specialist.py        # Specialist recommendation
│   ├── precautions.py       # Care recommendations
│   └── utils.py             # Utilities
│
├── data/                    # Data files
│   ├── disease_db.json      # Disease database
│   ├── specialists.json     # Specialist mapping
│   └── precautions.json     # Precautions data
│
├── tests/                   # Unit tests
│   ├── __init__.py
│   ├── conftest.py
│   ├── test_nlp_extractor.py
│   └── test_disease_engine.py
│
└── venv/                    # Virtual environment (created locally)
```

---

## Running the Application

### Start the App
```bash
streamlit run app.py
```

### Use the App
1. Enter symptoms in natural language (e.g., "I have fever, cough, and headache")
2. Click "Analyze Symptoms"
3. Review predictions and recommendations
4. Consult a healthcare professional

### Exit the App
Press `Ctrl+C` in the terminal

---

## Running Tests

### Run All Tests
```bash
pytest tests/ -v
```

### Run Specific Test File
```bash
pytest tests/test_disease_engine.py -v
```

### Run Tests with Coverage
```bash
pip install pytest-cov
pytest tests/ --cov=src
```

---

## Development

### Adding New Diseases

Edit `data/disease_db.json`:
```json
{
  "Your Disease": {
    "symptoms": ["symptom1", "symptom2", "symptom3"],
    "severity": "mild|moderate|high"
  }
}
```

Add specialist mapping in `data/specialists.json`:
```json
{
  "Your Disease": "Specialist Name"
}
```

Add precautions in `data/precautions.json`:
```json
{
  "Your Disease": [
    "Precaution 1",
    "Precaution 2",
    "Precaution 3"
  ]
}
```

### Modifying Emergency Symptoms

Edit `src/config.py`:
```python
EMERGENCY_SYMPTOMS = {
    "existing_symptom",
    "new_symptom",
    # Add more as needed
}
```

---

## Advanced Configuration

### Using Medical NER Models

To use more advanced NLP with medical models:

```bash
# Install transformers
pip install transformers

# Try medical NER model
pip install https://github.com/explosion/spacy-models/releases/download/en_ner_bc5cdr_md-3.8.0/en_ner_bc5cdr_md-3.8.0-py3-none-any.whl
```

Then update `src/config.py`:
```python
USE_MEDICAL_NER = True
NLP_MODEL = "en_ner_bc5cdr_md"
```

---

## Performance Tips

1. **First Run**: May take longer as spaCy model loads
2. **Caching**: Streamlit caches modules automatically
3. **Browser**: Use Chrome or Firefox for best experience
4. **RAM**: Requires ~500MB minimum

---

## Deployment

### Local Testing
```bash
streamlit run app.py
```

### Production Deployment

**Option 1: Streamlit Cloud**
```bash
# Push to GitHub
git push origin main

# Deploy at https://streamlit.io
```

**Option 2: Docker**
```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
RUN python -m spacy download en_core_web_sm
COPY . .
CMD ["streamlit", "run", "app.py"]
```

**Option 3: Heroku/Cloud Run**
See README.md for detailed instructions

---

## Uninstall

### Remove Virtual Environment
```bash
# Deactivate first
deactivate

# Remove venv
rmdir /s venv
```

### Keep Project Files
```bash
# Git repository will remain
git status
```

---

## Support & Resources

- **spaCy**: https://spacy.io/
- **Streamlit**: https://streamlit.io/
- **Plotly**: https://plotly.com/
- **Python**: https://www.python.org/

---

## Version Information

- Python: 3.8+
- Streamlit: 1.28.0+
- spaCy: 3.6.0+
- Plotly: 5.14.0+

---

**Last Updated**: 2024
**Status**: Production Ready ✅
