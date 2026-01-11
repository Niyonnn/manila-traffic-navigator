import streamlit as st
from predictor import predict_traffic
from visualizer import plot_incident_map, plot_incident_breakdown
from datetime import datetime

st.set_page_config(page_title="Metro Manila Navigator", layout="wide", page_icon="🇵🇭")

# Sidebar
with st.sidebar:
    st.title(" Traffic Forecaster")
    
    selected_city = st.selectbox("Select City", ["Quezon City", "Makati City", "Manila", "Pasig City", "Mandaluyong", "San Juan"])
    
    # Dynamic Time Inputs
    hour = st.slider("Hour of Day (0-23)", 0, 23, datetime.now().hour)
    day = st.selectbox("Day of Week", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
    
    if st.button("Predict Traffic", type="primary"):
        run_prediction = True
    else:
        run_prediction = False

# Main Page
st.title("🇵🇭 Metro Manila Traffic Navigator")

# Row 1: Prediction Result
if run_prediction:
    try:
        lanes = predict_traffic(selected_city, hour, day)
        
        col1, col2 = st.columns(2)
        with col1:
            st.metric("Predicted Blockage", f"{lanes} Lanes")
        with col2:
            if lanes > 1.5:
                st.error("Status: HEAVY CONGESTION EXPECTED")
            elif lanes > 1.0:
                st.warning("Status: MODERATE TRAFFIC")
            else:
                st.success("Status: LIGHT TRAFFIC")
                
    except Exception as e:
        st.error(f"Could not load model. Did you run the notebooks? Error: {e}")

st.markdown("---")

# Row 2: Visuals
col_map, col_stats = st.columns([3, 2])

with col_map:
    st.subheader(f" Accident Hotspots: {selected_city}")
    plot_incident_map(selected_city)

with col_stats:
    st.subheader(" Incident Analysis")
    st.pyplot(plot_incident_breakdown(selected_city))