import pandas as pd

def detect_anomalies(df: pd.DataFrame) -> dict:
    """Detects various anomalies in the support tickets data."""
    
    # 1. Unresolved critical tickets
    unresolved_critical = df[
        (df['priority'].isin(['High', 'Critical'])) & 
        (~df['status'].isin(['Resolved', 'Closed']))
    ]
    
    # 2. Resolution time outliers (using > 95th percentile)
    res_threshold = df['resolution_time_hrs'].quantile(0.95)
    resolution_outliers = df[df['resolution_time_hrs'] > res_threshold]
    
    # 3. Response time SLA breaches (SLA > 4 hours)
    sla_breaches = df[df['response_time_hrs'] > 4.0]
    
    # 4. Customer ratings <= 2
    low_ratings = df[df['customer_rating'] <= 2]
    import json
    def to_records(df_subset):
        return json.loads(df_subset.to_json(orient="records", date_format="iso"))

    return {
        "unresolved_critical_count": len(unresolved_critical),
        "unresolved_critical_tickets": to_records(unresolved_critical),
        "resolution_outliers_count": len(resolution_outliers),
        "resolution_outliers": to_records(resolution_outliers),
        "sla_breaches_count": len(sla_breaches),
        "sla_breaches": to_records(sla_breaches),
        "low_ratings_count": len(low_ratings),
        "low_ratings": to_records(low_ratings),
    }
