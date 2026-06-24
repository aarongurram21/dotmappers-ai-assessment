import pandas as pd
import os

DATA_FILE = "support_tickets.csv"

def load_tickets() -> pd.DataFrame:
    """Loads the support tickets data into a Pandas DataFrame."""
    if not os.path.exists(DATA_FILE):
        raise FileNotFoundError(f"Data file {DATA_FILE} not found.")
    
    df = pd.read_csv(DATA_FILE)
    
    # Basic data cleaning
    df['created_at'] = pd.to_datetime(df['created_at'])
    df['response_time_hrs'] = pd.to_numeric(df['response_time_hrs'], errors='coerce')
    df['resolution_time_hrs'] = pd.to_numeric(df['resolution_time_hrs'], errors='coerce')
    df['customer_rating'] = pd.to_numeric(df['customer_rating'], errors='coerce')
    
    return df
