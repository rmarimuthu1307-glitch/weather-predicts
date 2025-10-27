import streamlit as st
import requests
from datetime import datetime

# -------------------------------
# PAGE CONFIGURATION
# -------------------------------
st.set_page_config(page_title="🌦️ Weather Prediction App", page_icon="🌤️", layout="centered")

st.title("🌦️ Weather Prediction App")
st.write("Type a city name to check the current weather instantly!")

# -------------------------------
# USER INPUT
# -------------------------------
city = st.text_input("🏙️ Enter City Name:")

# 🔑 Your OpenWeatherMap API Key (replace with your real key)
api_key = "27e9ce644a28d509c8a7988e50c1c198"

# -------------------------------
# FUNCTION TO FETCH WEATHER DATA
# -------------------------------
def get_weather(city):
    base_url = "https://api.openweathermap.org/data/2.5/weather?"
    complete_url = f"{base_url}q={city}&appid={api_key}&units=metric"
    response = requests.get(complete_url)
    return response.json()

# -------------------------------
# DISPLAY WEATHER DETAILS
# -------------------------------
if st.button("Get Weather"):
    if not city:
        st.warning("⚠️ Please enter a city name.")
    else:
        data = get_weather(city)

        if data.get("cod") == 200:  # ✅ Success
            weather_main = data["weather"][0]["main"]
            weather_desc = data["weather"][0]["description"].title()
            temp = data["main"]["temp"]
            humidity = data["main"]["humidity"]
            wind_speed = data["wind"]["speed"]
            country = data["sys"]["country"]
            date_time = datetime.now().strftime("%d %b %Y | %I:%M:%S %p")

            # Display Results
            st.success(f"Weather for **{city.title()}, {country}** on {date_time}")
            st.markdown("---")
            col1, col2, col3 = st.columns(3)
            col1.metric("🌡️ Temperature", f"{temp} °C")
            col2.metric("💧 Humidity", f"{humidity}%")
            col3.metric("🌬️ Wind Speed", f"{wind_speed} m/s")

            st.markdown(f"**Condition:** {weather_main} - {weather_desc}")
            st.markdown("---")

        else:
            # Show error message if API fails
            st.error(f"❌ Error: {data.get('message', 'Unable to fetch weather data.')}")

# -------------------------------
# FOOTER
# -------------------------------
st.caption("Made with ❤️ using Streamlit and OpenWeatherMap API.")
