from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from data_loader import load_tickets
from anomaly_engine import detect_anomalies
from query_engine import process_query
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = FastAPI(
    title="AI Support Ticket Analysis API",
    description="Backend API for querying and analyzing support tickets.",
    version="1.0.0"
)

class QueryRequest(BaseModel):
    query: str

@app.get("/health")
def health_check():
    """Returns the API status."""
    return {"status": "ok"}

@app.get("/anomalies")
def get_anomalies():
    """Detects and returns anomalies in the ticket data."""
    try:
        df = load_tickets()
        anomalies = detect_anomalies(df)
        return {"status": "success", "data": anomalies}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/query")
def run_query(request: QueryRequest):
    """Answers a natural language question based on ticket data."""
    try:
        df = load_tickets()
        answer = process_query(df, request.query)
        return {"status": "success", "answer": answer}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
