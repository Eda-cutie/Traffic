import streamlit as st
import pandas as pd
import plotly.express as px
from simulation import generate_traffic_data
from control import rule_based_signal_control
from prediction import predict_traffic
from kpi import compute_kpis

st.set_page_config(page_title="Smart Traffic Management System", layout="wide")

st.title("Smart Traffic Management Dashboard")

# --- Simulation ---
st.sidebar.header("Simulation Settings")
num_intersections = st.sidebar.slider("Number of Intersections", 1, 5, 3)
num_steps = st.sidebar.slider("Simulation Steps", 10, 100, 50)

df = generate_traffic_data(num_intersections=num_intersections, num_steps=num_steps)
st.subheader("Simulated Traffic Data")
st.dataframe(df.head(20))

# --- Prediction ---
predictions = predict_traffic(df)
st.subheader("Predicted Traffic for Next Step")
st.table(pd.DataFrame(predictions))

# --- Adaptive Signal Control ---
st.subheader("Adaptive Signal Timing (Rule-Based)")
control_results = []
for p in predictions:
    green_time = rule_based_signal_control(p['predicted_count'])
    control_results.append({'intersection_id': p['intersection_id'], 'green_time_sec': green_time})
st.table(pd.DataFrame(control_results))

# --- KPI Visualization ---
st.subheader("KPIs")
kpis = compute_kpis(df)
st.write(kpis)

# --- Live Charts ---
st.subheader("Traffic Trends")
fig = px.line(df, x='timestamp', y='vehicle_count', color='intersection_id', title="Vehicle Count Over Time")
st.plotly_chart(fig, use_container_width=True)

# --- Export CSV ---
st.subheader("Download Data")
st.download_button(
    label="Download Traffic Report",
    data=df.to_csv(index=False),
    file_name='traffic_report.csv',
    mime='text/csv'
)

# --- Fixed vs Adaptive Comparison ---
st.subheader("Fixed vs Adaptive Traffic Control Comparison")
fixed_green = 30
adaptive_green = [rule_based_signal_control(p['predicted_count']) for p in predictions]
comparison_df = pd.DataFrame({
    'Intersection': [p['intersection_id'] for p in predictions],
    'Fixed_Green': [fixed_green]*len(predictions),
    'Adaptive_Green': adaptive_green
})
st.bar_chart(comparison_df.set_index('Intersection'))
