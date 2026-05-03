import streamlit as st
import random
from utils import get_system_decision, get_ai_insight

# Setup the main page configuration
st.set_page_config(page_title="SmartSense AI", page_icon="🌡️", layout="centered")

st.title("🌡️ SmartSense AI")
st.subheader("Intelligent IoT Monitoring Assistant")

st.markdown("""
Welcome to **SmartSense AI**! This dashboard simulates an intelligent environmental monitoring and energy management system. 
It uses rule-based logic (similar to an Arduino with an LM35 sensor) to make decisions based on temperature and occupancy, 
and integrates Google's Gemini AI to explain its actions in plain English.
""")

# Sidebar for simulation controls
st.sidebar.header("⚙️ Sensor Inputs")

# Auto mode toggle for random values
auto_mode = st.sidebar.toggle("Auto Mode (Simulate Sensor Data)")

if auto_mode:
    temperature = round(random.uniform(12.0, 38.0), 1)
    occupancy = random.randint(0, 5)
    st.sidebar.info("Auto Mode is ON. Sensor values are randomly updating.")
else:
    temperature = st.sidebar.slider("Temperature (°C)", min_value=10.0, max_value=40.0, value=24.0, step=0.5)
    occupancy = st.sidebar.number_input("Occupancy (Number of people)", min_value=0, max_value=20, value=1, step=1)

# Display current sensor readings
col1, col2 = st.columns(2)
with col1:
    st.metric(label="Current Temperature", value=f"{temperature} °C")
with col2:
    st.metric(label="Room Occupancy", value=f"{occupancy} Person(s)")

# Run our core decision logic
decision, basic_reason = get_system_decision(temperature, occupancy)

# Display System Status
st.header("⚡ System Status")
status_color = "green" if decision == "OFF" else "blue" if decision == "COOLING ON" else "orange" if decision == "HEATING ON" else "gray"
st.markdown(f"### Recommendation: :{status_color}[{decision}]")
st.write(f"**Logic Engine Output:** {basic_reason}")

# Fetch and display AI Insights
st.header("🤖 AI Insight (Powered by Gemini)")
with st.spinner("Generating AI explanation..."):
    ai_insight = get_ai_insight(temperature, occupancy, decision, basic_reason)
    st.info(ai_insight)

# Bonus Feature: Alerts based on extreme conditions
st.divider()
if temperature > 30 and occupancy > 0:
    st.warning("🚨 Alert: High temperature detected! Cooling is highly recommended to maintain comfort.")
elif temperature < 15 and occupancy > 0:
    st.warning("🚨 Alert: Low temperature detected! Heating is required.")
elif occupancy == 0 and decision != "OFF":
    # Should not happen with our logic, but just in case
    st.warning("🚨 Alert: System is running in an empty room. Wasting energy!")

st.caption("Built for Hackathon | Powered by Python, Streamlit & Google Gemini API")
