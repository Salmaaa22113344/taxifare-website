import streamlit as st
import requests
import datetime
from streamlit_folium import st_folium
import folium

# --- Page config ---
st.set_page_config(
    page_title="🚕 Taxi Fare Prediction",
    page_icon="🚕",
    layout="wide"
)

# --- Custom CSS (متوازن وبدون تأثير سلبي على المكونات) ---
page_style = """
<style>
/* خلفية بتدرج وردي ناعم */
[data-testid="stAppViewContainer"] {
    background: linear-gradient(to bottom right, #ffe6f9, #ffcce0);
}

/* العنوان */
h1 {
    text-align: center;
    background: -webkit-linear-gradient(#d946ef, #f472b6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    font-size: 3rem;
    font-weight: 800;
}
h4 {
    text-align: center;
    color: #5a005a;
    font-size: 1.3rem;
}

/* الكروت */
.card {
    background-color: rgba(255, 255, 255, 0.7);
    border-radius: 15px;
    padding: 25px;
    box-shadow: 0 4px 20px rgba(255, 105, 180, 0.2);
}

/* الأزرار */
.stButton > button {
    background: linear-gradient(to right, #d946ef, #f472b6);
    color: white;
    border-radius: 10px;
    font-size: 18px;
    font-weight: bold;
    border: none;
    padding: 10px 20px;
}
.stButton > button:hover {
    background: linear-gradient(to right, #ec4899, #d946ef);
}

/* النصوص */
label, p, span, div {
    color: #5a005a !important;
    font-family: "Poppins", sans-serif;
}
</style>
"""
st.markdown(page_style, unsafe_allow_html=True)

# --- Title ---
st.markdown("""
<h1>🚕 Taxi Fare Prediction App</h1>
<h4>Enter your trip details to get your <b>Predicted Fare</b> instantly 💸</h4>
""", unsafe_allow_html=True)

st.write("---")

# --- Layout ---
col_inputs, col_output = st.columns([1, 2])

with col_inputs:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("📍 Trip Details")
    pickup_date = st.date_input("📅 Pickup Date", datetime.date(2025, 1, 1))
    pickup_time = st.time_input("⏰ Pickup Time", datetime.time(12, 0))
    pickup_longitude = st.number_input("📍 Pickup Longitude", value=2.3522)
    pickup_latitude = st.number_input("📍 Pickup Latitude", value=48.8566)
    dropoff_longitude = st.number_input("🏁 Dropoff Longitude", value=2.295)
    dropoff_latitude = st.number_input("🏁 Dropoff Latitude", value=48.8738)
    passenger_count = st.slider("👥 Passenger Count", 1, 8, 1)
    predict_btn = st.button("🔮 Predict Fare", use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

pickup_datetime = f"{pickup_date} {pickup_time}"

with col_output:
    st.markdown("<div class='card'>", unsafe_allow_html=True)
    st.subheader("🗺️ Trip Preview")
    
    # Map section
    m = folium.Map(location=[pickup_latitude, pickup_longitude], zoom_start=12)
    folium.Marker([pickup_latitude, pickup_longitude],
                  tooltip="Pickup Location",
                  icon=folium.Icon(color="green", icon="play")).add_to(m)
    folium.Marker([dropoff_latitude, dropoff_longitude],
                  tooltip="Dropoff Location",
                  icon=folium.Icon(color="red", icon="stop")).add_to(m)
    folium.PolyLine([[pickup_latitude, pickup_longitude],
                     [dropoff_latitude, dropoff_longitude]],
                    color="purple", weight=3, opacity=0.8).add_to(m)
    st_folium(m, width=700, height=400)
    st.markdown("</div>", unsafe_allow_html=True)
    
    # Prediction section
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
