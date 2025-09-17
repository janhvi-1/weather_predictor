import streamlit as st
from predictor import predict_weather
from utils import describe_weather

st.title("🌤 Weather Predictor Simulator")
st.write("Enter simple weather parameters to predict the forecast.")

# User inputs
temp = st.slider("Temperature (°C)", min_value=-10, max_value=50, value=25)
humidity = st.slider("Humidity (%)", min_value=0, max_value=100, value=50)
wind = st.slider("Wind Speed (km/h)", min_value=0, max_value=50, value=10)

# Predict button
if st.button("Predict Weather"):
    prediction = predict_weather(temp, humidity, wind)
    description = describe_weather(prediction)

    st.subheader(f"Predicted Weather: {prediction}")
    st.info(description)