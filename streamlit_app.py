import streamlit as st
import requests
import pandas as pd
import plotly.express as px
from data_loader import load_tickets

API_URL = "http://localhost:8000"

st.set_page_config(page_title="AI Support Tickets", page_icon="🎫", layout="wide")

# Custom CSS for modern styling
st.markdown("""
<style>
    .kpi-card {
        background-color: #1e1e2f;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.3);
        text-align: center;
        margin-bottom: 20px;
    }
    .kpi-value {
        font-size: 2.5rem;
        font-weight: bold;
        color: #4ade80;
    }
    .kpi-title {
        font-size: 1.1rem;
        color: #9ca3af;
        text-transform: uppercase;
        letter-spacing: 1px;
    }
</style>
""", unsafe_allow_html=True)

st.title("🎫 AI Support Ticket Analysis System")

# Load data locally for basic charts to keep architecture simple
try:
    df = load_tickets()
except Exception as e:
    st.error(f"Error loading data: {e}")
    st.stop()

# --- KPIs ---
st.header("Dashboard Overview")
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Total Tickets</div>
            <div class="kpi-value">{len(df)}</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    open_tickets = len(df[df['status'].isin(['Open', 'Pending'])])
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Open/Pending</div>
            <div class="kpi-value">{open_tickets}</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    avg_res_time = df['resolution_time_hrs'].mean()
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Avg Resolution (hrs)</div>
            <div class="kpi-value">{avg_res_time:.1f}</div>
        </div>
    """, unsafe_allow_html=True)

with col4:
    avg_rating = df['customer_rating'].mean()
    st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Avg Rating</div>
            <div class="kpi-value">{avg_rating:.1f}/5</div>
        </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# --- Charts ---
col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    st.subheader("Tickets by Category")
    cat_counts = df['category'].value_counts().reset_index()
    cat_counts.columns = ['Category', 'Count']
    fig_cat = px.bar(cat_counts, x='Category', y='Count', color='Category', template='plotly_dark')
    st.plotly_chart(fig_cat, use_container_width=True)

with col_chart2:
    st.subheader("Tickets by Status")
    status_counts = df['status'].value_counts().reset_index()
    status_counts.columns = ['Status', 'Count']
    fig_status = px.pie(status_counts, names='Status', values='Count', hole=0.4, template='plotly_dark')
    st.plotly_chart(fig_status, use_container_width=True)

st.markdown("---")

# --- Anomalies ---
st.header("⚠️ Anomalies & Alerts")
try:
    resp = requests.get(f"{API_URL}/anomalies")
    if resp.status_code == 200:
        anomalies = resp.json().get("data", {})
        
        tab1, tab2, tab3, tab4 = st.tabs([
            "Unresolved Critical", 
            "SLA Breaches (>4h)", 
            "Resolution Outliers", 
            "Low Ratings (<=2)"
        ])
        
        with tab1:
            st.warning(f"Found {anomalies.get('unresolved_critical_count', 0)} unresolved critical/high tickets.")
            if anomalies.get("unresolved_critical_count", 0) > 0:
                st.dataframe(pd.DataFrame(anomalies.get("unresolved_critical_tickets")), use_container_width=True)
                
        with tab2:
            st.error(f"Found {anomalies.get('sla_breaches_count', 0)} SLA breaches.")
            if anomalies.get("sla_breaches_count", 0) > 0:
                st.dataframe(pd.DataFrame(anomalies.get("sla_breaches")), use_container_width=True)
                
        with tab3:
            st.info(f"Found {anomalies.get('resolution_outliers_count', 0)} resolution time outliers.")
            if anomalies.get("resolution_outliers_count", 0) > 0:
                st.dataframe(pd.DataFrame(anomalies.get("resolution_outliers")), use_container_width=True)
                
        with tab4:
            st.error(f"Found {anomalies.get('low_ratings_count', 0)} low ratings.")
            if anomalies.get("low_ratings_count", 0) > 0:
                st.dataframe(pd.DataFrame(anomalies.get("low_ratings")), use_container_width=True)
    else:
        st.error("Failed to fetch anomalies from API. Is the backend running?")
except Exception as e:
    st.error(f"Could not connect to backend: {e}")

st.markdown("---")

# --- Chat Interface ---
st.header("💬 Ask AI Analyst")
st.write("Ask any question about the support tickets data (e.g., 'Which agent resolved the most tickets?' or 'What is the average rating for the billing category?').")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Ask a question..."):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
        
    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("Analyzing data..."):
            try:
                res = requests.post(f"{API_URL}/query", json={"query": prompt})
                if res.status_code == 200:
                    answer = res.json().get("answer", "No answer provided.")
                else:
                    answer = f"Error: {res.text}"
            except Exception as e:
                answer = f"Connection error: {e}. Ensure the FastAPI backend is running."
        
        st.markdown(answer)
        st.session_state.messages.append({"role": "assistant", "content": answer})
