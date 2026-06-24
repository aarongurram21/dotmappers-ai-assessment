# AI Support Ticket Analysis System

A simple, professional, and robust system for analyzing customer support tickets using Pandas, FastAPI, local Ollama (Mistral), and Streamlit.

## Setup Instructions

1. **Install Dependencies**
   We highly recommend using a virtual environment. Run the following commands to create and activate a virtual environment, and install dependencies:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

2. **Ensure Ollama is Running**
   Make sure you have [Ollama](https://ollama.com/) installed and the `mistral` model pulled. Run this in a separate terminal:
   ```bash
   ollama run mistral
   ```

3. **Run the Backend API (FastAPI)**
   Keep your virtual environment activated and start the backend on port 8000:
   ```bash
   python -m uvicorn main:app --port 8000
   ```
   The API will be available at `http://127.0.0.1:8000`. 
   You can view the API documentation at `http://127.0.0.1:8000/docs`.

4. **Run the Frontend Dashboard (Streamlit)**
   Open a new terminal, activate the virtual environment again, and run Streamlit:
   ```bash
   source venv/bin/activate
   python -m streamlit run streamlit_app.py
   ```
   The dashboard will automatically open in your default web browser (typically at `http://localhost:8501`).

## Features
- **Dashboard**: High-level KPIs and interactive ticket distribution charts.
- **Anomalies Engine**: Automatically flags unresolved critical tickets, SLA breaches (>4h), resolution outliers, and low customer ratings (<=2).
- **AI Query Engine**: Ask any natural language question about your support data in the Chat Interface. The system utilizes a local Ollama Mistral model acting as an expert data analyst on your dataset.

## Architecture
`support_tickets.csv` → `pandas` → `FastAPI backend` → `Local Ollama Mistral` → `Streamlit frontend`

Built without over-engineering (no complex vector DBs or multi-agent systems required).
