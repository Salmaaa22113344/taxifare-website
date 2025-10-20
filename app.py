import streamlit as st
import requests
import datetime
from streamlit_folium import st_folium
import folium

# --- Page Config ---
st.set_page_config(
    page_title="🚕 Taxi Fare Prediction",
    page_icon="🚕",
    layout="wide",
)

# --- Custom CSS for Styling ---
st.markdown("""
    <style>
        body {
            background-color: #1e1e2e;
            color: white;
        }
        .main {
            background-color: #2a2a3b;
            color: white;
            border-radius: 15px;
            padding: 2rem;
            box-shadow: 0 0 20px rgba(0, 255, 170, 0.15);
        }
        h1 {
            text-align: center;
            color: #00e0a8;
            font-size: 3rem !important;
            font-weight: 800;
        }
        h4 {
            text-align: center;
            color: #d1d1d1;
            font-weight: 400;
            margin-bottom: 2rem;
        }
        .stButton>button {
            background: #00e0a8;
            color: #1e1e2e;
            border: none;
            border-radius: 12px;
            padding: 0.7em 1.5em;
            font-size: 1.1em;
            font-weight: bold;
            transition: 0.3s;
        }
        .stButton>button:hover {
            background: #00ffbf;
            transform: scale(1.03);
            color: black;
        }
        label {
            color: #e8e8e8 !important;
            font-weight: 500 !important;
        }
        .stNumberInput, .stDateInput, .stTimeInput {
            background-color: #333447;
            color: white !important;
        }
        .stSlider label {
            color: white !important;
        }
        .block-container {
            padding-top: 2rem;
        }
    </style>
""", unsafe_allow_html=True)

# --- Title ---
st.markdown("<h1>🚕 Taxi Fare Prediction App</h1>", unsafe_allow_html=True)
st.markdown("<h4>Enter your trip details to get an accurate fare instantly 💸</h4>", unsafe_allow_html=True)
st.write("---")

# --- Layout ---
col_inputs, col_output = st.columns([1, 2])

with col_inputs:
    st.subheader("📍 Trip Details")
    pickup_date = st.date_input("📅 Pickup Date", datetime.date(2025, 1, 1))
    pickup_time = st.time_input("⏰ Pickup Time", datetime.time(12, 0))
    pickup_longitude = st.number_input("📍 Pickup Longitude", value=2.3522)
    pickup_latitude = st.number_input("📍 Pickup Latitude", value=48.8566)
    dropoff_longitude = st.number_input("📍 Dropoff Longitude", value=2.295)
    dropoff_latitude = st.number_input("📍 Dropoff Latitude", value=48.8738)
    passenger_count = st.slider("👥 Passenger Count", 1, 8, 1)
    st.write("")
    predict_btn = st.button("🔮 Predict Fare", use_container_width=True)

pickup_datetime = f"{pickup_date} {pickup_time}"

with col_output:
    st.subheader("🗺 Trip Preview")
    m = folium.Map(location=[pickup_latitude, pickup_longitude], zoom_start=12)
    folium.Marker(
        [pickup_latitude, pickup_longitude],
        tooltip="Pickup Location",
        icon=folium.Icon(color="green", icon="play")
    ).add_to(m)
    folium.Marker(
        [dropoff_latitude, dropoff_longitude],
        tooltip="Dropoff Location",
        icon=folium.Icon(color="red", icon="stop")
    ).add_to(m)
    folium.PolyLine(
        locations=[[pickup_latitude, pickup_longitude], [dropoff_latitude, dropoff_longitude]],
        color="#00e0a8", weight=3, opacity=0.8
    ).add_to(m)
    st_folium(m, width=750, height=420)

    if predict_btn:
        url = "https://taxifare.lewagon.ai/predict"
        params = {
            "pickup_datetime": pickup_datetime,
            "pickup_longitude": pickup_longitude,
            "pickup_latitude": pickup_latitude,
            "dropoff_longitude": dropoff_longitude,
            "dropoff_latitude": dropoff_latitude,
            "passenger_count": passenger_count
        }
        response = requests.get(url, params=params)
        if response.status_code == 200:
            result = response.json()
            st.success(f"💰 Predicted Fare: ${result['fare']:.2f}", icon="💸")
        else:
            st.error("❌ Error connecting to the API.")
