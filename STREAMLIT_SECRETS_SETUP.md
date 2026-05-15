# 🔐 Streamlit Secrets Setup Guide

## Local Development Setup

### Step 1: Create `.streamlit/secrets.toml`
Located in your project folder at `.streamlit/secrets.toml`

```toml
# DeepSeek API Configuration
DEEPSEEK_API_KEY = "sk-6ee8795c1deb4528880fc2275e2bfa9e"
DEEPSEEK_BASE_URL = "https://api.deepseek.com"
DEEPSEEK_MODEL = "deepseek-chat"
DEEPSEEK_TIMEOUT = 25
```

### Step 2: Update `.gitignore` (IMPORTANT!)
Make sure `.streamlit/secrets.toml` is in `.gitignore` to prevent exposing API keys:

```
.streamlit/secrets.toml
.env
.env.local
```

### Step 3: Access in Code
```python
import streamlit as st

api_key = st.secrets["DEEPSEEK_API_KEY"]
base_url = st.secrets["DEEPSEEK_BASE_URL"]
model = st.secrets["DEEPSEEK_MODEL"]
```

---

## 🚀 Streamlit Cloud Deployment Setup

### Step 1: Go to Streamlit Cloud Dashboard
1. Visit https://share.streamlit.io
2. Sign in with your GitHub account
3. Click on your deployed app (or deploy a new one)

### Step 2: Configure Secrets
1. Click the **three dots (⋮)** menu → **Settings**
2. Click on **Secrets** tab
3. Paste your secrets in the editor:

```toml
DEEPSEEK_API_KEY = "sk-6ee8795c1deb4528880fc2275e2bfa9e"
DEEPSEEK_BASE_URL = "https://api.deepseek.com"
DEEPSEEK_MODEL = "deepseek-chat"
DEEPSEEK_TIMEOUT = 25
```

### Step 3: Save & Redeploy
- Click **Save**
- App will automatically restart with new secrets
- ✅ Done!

---

## ⚠️ Security Best Practices

✅ **DO:**
- Store API keys in `.streamlit/secrets.toml` (local only)
- Add `.streamlit/secrets.toml` to `.gitignore`
- Use Streamlit Cloud's Secrets manager for production
- Rotate API keys periodically

❌ **DON'T:**
- Commit `secrets.toml` to GitHub
- Hardcode API keys in app.py
- Share API keys in messages/emails
- Expose keys in public repositories

---

## 📚 Accessing Secrets in Your App

```python
import streamlit as st
import os
from dotenv import load_dotenv

# For local development
load_dotenv()

# Access API key (works in local dev & Streamlit Cloud)
DEEPSEEK_API_KEY = st.secrets.get("DEEPSEEK_API_KEY") or os.getenv("DEEPSEEK_API_KEY")
DEEPSEEK_BASE_URL = st.secrets.get("DEEPSEEK_BASE_URL") or os.getenv("DEEPSEEK_BASE_URL", "https://api.deepseek.com")
DEEPSEEK_MODEL = st.secrets.get("DEEPSEEK_MODEL") or os.getenv("DEEPSEEK_MODEL", "deepseek-chat")

if not DEEPSEEK_API_KEY:
    st.error("❌ DEEPSEEK_API_KEY not configured. Please set it in Streamlit Secrets.")
```

---

## 🔗 Links
- DeepSeek Platform: https://platform.deepseek.com
- Your API Keys: https://platform.deepseek.com/api_keys
- Streamlit Docs: https://docs.streamlit.io/streamlit-community-cloud/deploy-your-app/secrets-management
