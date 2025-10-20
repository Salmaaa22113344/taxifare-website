import streamlit as st
import requests
import datetime
from streamlit_folium import st_folium
import folium

# --- Page config ---
st.set_page_config(
    page_title="🚕 Taxi Fare Prediction",
    page_icon="🚕",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --- Title & description ---
st.markdown("<h1 style='text-align: center; color: #6a0dad;'>🚕 Taxi Fare Prediction App</h1>", unsafe_allow_html=True)
st.markdown(
    "<h4 style='text-align: center;'>Enter your trip details to get a <b>predicted fare</b> using Le Wagon API</h4>",
    unsafe_allow_html=True
)

st.write("---")

# --- Layout: inputs on left, map & result on right ---
col_inputs, col_output = st.columns([1, 2])

with col_inputs:
    st.header("Trip Details")
    pickup_date = st.date_input("📅 Pickup Date", datetime.date(2025, 1, 1))
    pickup_time = st.time_input("⏰ Pickup Time", datetime.time(12, 0))
    pickup_longitude = st.number_input("📍 Pickup Longitude", value=2.3522)
    pickup_latitude = st.number_input("📍 Pickup Latitude", value=48.8566)
    dropoff_longitude = st.number_input("📍 Dropoff Longitude", value=2.295)
    dropoff_latitude = st.number_input("📍 Dropoff Latitude", value=48.8738)
    passenger_count = st.slider("👥 Passenger Count", 1, 8, 1)
    
    st.write("")  # spacer
    predict_btn = st.button("🔮 Predict Fare", use_container_width=True)

# --- Combine datetime ---
pickup_datetime = f"{pickup_date} {pickup_time}"

with col_output:
    st.header("Trip Preview 🗺")
    
    # --- Map ---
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
        color="blue", weight=3, opacity=0.8
    ).add_to(m)
    st_folium(m, width=700, height=400)
    
    # --- Fare Prediction ---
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
            st.error("❌ Error connecting to the API.")