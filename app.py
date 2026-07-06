
import streamlit as st
import pandas as pd
import random
import time

# Set page config for a professional dark/command center theme
st.set_page_config(page_title="ResqueRoute Commander", layout="wide")

# 1. Mock Database Layers (OSM Assets & HDX Vulnerability Data)
@st.cache_data
def load_mock_infrastructure():
    return pd.DataFrame([
        {"Facility Name": "Pasig Central Elementary School", "Type": "School (Multi-Story Verified)", "Capacity": "500 pax", "Elevation": "High Ground", "Lat": 14.5584, "Lon": 121.0614},
        {"Facility Name": "Marikina Sports Complex", "Type": "Stadium / Gym", "Capacity": "1200 pax", "Elevation": "Elevated Structure", "Lat": 14.6512, "Lon": 121.1019},
        {"Facility Name": "Santolan Multi-Purpose Hall", "Type": "Community Centre", "Capacity": "200 pax", "Elevation": "Medium Ground", "Lat": 14.6131, "Lon": 121.0825},
        {"Facility Name": "Rosario Barangay Gym", "Type": "Gym / Covered Court", "Capacity": "350 pax", "Elevation": "High Ground", "Lat": 14.5812, "Lon": 121.0634}
    ])

infra_df = load_mock_infrastructure()

# 2. Main Interface Header
st.title("🛰️ ResqueRoute Dashboard")
st.subheader("Decision Intelligence Platform for Disaster Response & Resource Dispatch")

col1, col2 = st.columns([1, 2])

with col1:
    st.markdown("### 🔔 Live Citizen Distress Feed")
    st.caption("Paste an unstructured distress signal below to simulate real-time AI extraction and routing.")

    # Pre-populated sample message for easy demo recording
    sample_msg = "Help, water is at chest level here near the gym in Rosario, there are 2 elderly people and 3 kids trapped on the roof!"
    user_input = st.text_area("Incoming Text Signal:", value=sample_msg, height=120)

    process_btn = st.button("⚡ Process & Route Incident", type="primary")

with col2:
    st.markdown("### 🗺️ Operational Dispatch Intelligence")

    if process_btn and user_input:
        with st.spinner("Gemini API extracting entities and structural constraints..."):
            time.sleep(1.5) # Emulate API network latency

            # Simulated Structured Extraction Output from Gemini
            st.toast("Successfully processed signal via Gemini Layer!", icon="✅")

            # Metrics Row
            m1, m2, m3 = st.columns(3)
            m1.metric("Urgency Level", "CRITICAL", delta="Immediate Action Needed", delta_color="inverse")
            m2.metric("Vulnerable Count", "5 Persons", "2 Elderly / 3 Kids")
            m3.metric("Target Sector", "Rosario Sector", "Matched via OSM Data")

            # Optimal Routing Logic Visualization
            st.markdown("#### 🚀 Recommended Action Framework")
            matched_shelter = infra_df.iloc[3] # Automatically match Rosario for the demo

            st.info(f"**Optimal Destination Assigned:** {matched_shelter['Facility Name']} ({matched_shelter['Type']})")

            # Data Frame Displaying Context Verification
            st.markdown("**Infrastructure Verification Matrix:**")
            st.dataframe(infra_df, use_container_width=True)

            st.success("🎯 **Justification:** Target shelter verified as *High Ground* with adequate capacity. Dispatching rescue vessel directly to coordinates extracted from feed.")
    else:
        st.warning("👈 Awaiting active input stream. Click 'Process & Route Incident' to run the pipeline.")

# Footer Branding
st.markdown("---")
st.caption("ResqueRoute • Built using Google Cloud Serverless Architecture and Gemini Models.")
