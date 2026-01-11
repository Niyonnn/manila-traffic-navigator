import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Load the data only once to save speed
@st.cache_data
def load_data():
    # Use the clustered data from your Unsupervised Notebook if available
    # Otherwise use the raw data
    path = os.path.join(os.path.dirname(__file__), '../data/mmda_traffic_clustered.csv')
    if not os.path.exists(path):
        path = os.path.join(os.path.dirname(__file__), '../data/data_mmda_traffic_spatial.csv')
    
    df = pd.read_csv(path)
    # Ensure simplified types for charts
    if 'Type' in df.columns:
        df['Simple_Type'] = df['Type'].apply(lambda x: 'Accident' if 'ACCIDENT' in str(x).upper() else ('Stalled' if 'STALLED' in str(x).upper() else 'Other'))
    return df

def plot_incident_map(city_filter=None):
    df = load_data()
    
    # Filter by city if selected
    if city_filter and city_filter != "All Metro Manila":
        df = df[df['City'] == city_filter]
        
    # Streamlit Map requires columns named 'lat' and 'lon'
    map_data = df.rename(columns={'Latitude': 'lat', 'Longitude': 'lon'})
    st.map(map_data[['lat', 'lon']].dropna())

def plot_incident_breakdown(city_filter):
    df = load_data()
    if city_filter and city_filter != "All Metro Manila":
        df = df[df['City'] == city_filter]
        
    # Count incident types
    counts = df['Simple_Type'].value_counts()
    
    # Plot
    fig, ax = plt.subplots(figsize=(6, 4))
    sns.barplot(x=counts.index, y=counts.values, palette="viridis", ax=ax)
    ax.set_title(f"Incident Types in {city_filter}")
    ax.set_ylabel("Count")
    sns.despine()
    return fig