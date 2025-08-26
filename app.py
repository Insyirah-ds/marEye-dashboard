import streamlit as st
import pandas as pd
import time
import random
from datetime import datetime   # 🔥 tambahan untuk tarikh & masa

st.set_page_config(page_title="MarEye Dashboard", page_icon="🌊", layout="wide")

st.title("🌊 MarEye Dashboard")
st.subheader("AI + IoT Powered Marine Pollution Monitoring")

# Store data
if "data_log" not in st.session_state:
    st.session_state.data_log = []

placeholder = st.empty()

# Simulate 30 updates
for i in range(30):
    # Generate fake sensor data
    sensor_data = {
        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),  # ⏱ tarikh & masa
        "pH": round(random.uniform(6.5, 9.0), 2),
        "Turbidity (NTU)": round(random.uniform(1, 100), 1),
        "Temperature (°C)": round(random.uniform(20, 35), 1),
        "Waste Type": random.choice(["Plastic", "Oil", "Microplastics", "None"]),
        "Location": random.choice(["Port Klang", "Johor Strait", "Langkawi", "Kota Kinabalu"])
    }

    st.session_state.data_log.append(sensor_data)
    df = pd.DataFrame(st.session_state.data_log)

    with placeholder.container():
        st.markdown(f"📅 **Current Time:** {sensor_data['Timestamp']}")  # 👈 papar tarikh/masa

        col1, col2 = st.columns(2)

        with col1:
            st.metric("🌡 Temperature (°C)", sensor_data["Temperature (°C)"])
            st.metric("🌊 pH Level", sensor_data["pH"])
            st.metric("💧 Turbidity (NTU)", sensor_data["Turbidity (NTU)"])

        with col2:
            st.write("♻ **Waste Detected:**", sensor_data["Waste Type"])
            st.write("📍 **Location:**", sensor_data["Location"])

        st.markdown("---")
        st.subheader("📈 Water Quality Trends")
        st.line_chart(df[["pH", "Turbidity (NTU)", "Temperature (°C)"]])

        st.subheader("♻ Waste Detection Summary")
        st.bar_chart(df["Waste Type"].value_counts())

        st.subheader("📍 Location Monitoring")
        st.bar_chart(df["Location"].value_counts())

    time.sleep(1)
