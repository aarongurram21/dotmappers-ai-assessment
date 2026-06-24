import pandas as pd
import requests

def process_query(df: pd.DataFrame, query: str) -> str:
    """Processes a natural language query using local Ollama (Mistral) and the provided DataFrame."""
    
    # Convert DataFrame to a compact CSV representation
    csv_context = df.to_csv(index=False)
    
    system_prompt = (
        "You are an expert Data Analyst AI for a Support Ticket Analysis System. "
        "You are provided with a dataset of support tickets in CSV format. "
        "Your job is to answer the user's questions accurately, based strictly on the provided data. "
        "Do not make up any information. If the answer cannot be found in the data, say so. "
        "Keep your answers concise, professional, and directly address the user's question. "
        "Only output the final answer."
    )
    
    user_prompt = f"Data:\n{csv_context}\n\nQuestion: {query}"
    
    url = "http://localhost:11434/api/chat"
    payload = {
        "model": "mistral",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ],
        "stream": False,
        "options": {
            "temperature": 0.0
        }
    }
    
    try:
        response = requests.post(url, json=payload)
        response.raise_for_status()
        return response.json()['message']['content']
    except requests.exceptions.RequestException as e:
        return f"Error connecting to local Ollama (ensure it is running): {e}"
