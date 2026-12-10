# Intelligent Content Analyzer

Phase 2 establishes the project structure, navigation, and initial dashboard. Analysis,
document processing, database storage, and history features are added in later phases.

## Setup

```powershell
cd intelligent-content-analyzer
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and replace the example database URL when PostgreSQL is configured.

## Run

```powershell
streamlit run app.py
```

## Deploy to Vercel

`app.py` exports the Streamlit ASGI application for Vercel's Python runtime.
The Streamlit interface itself is defined in `streamlit_app.py`.
