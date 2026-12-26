"""Rain dashboard.  Run:  streamlit run app.py"""
import requests
import streamlit as st

from weather import find_city, get_forecast, local_now, rain_windows

st.set_page_config(page_title="Rain Alert", page_icon="☔")
st.title("☔ Rain Alert")


@st.cache_data(ttl=900)          # ask the free service at most once in 15 minutes per city
def load(name):
    city = find_city(name)
    return city, get_forecast(city["latitude"], city["longitude"]) if city else None


name = st.text_input("City", "Kolkata").strip()
limit = st.slider("Count it as rain when the chance is at least (%)", 30, 90, 60, 5)
if not name:
    st.stop()
try:
    city, data = load(name)
except requests.RequestException:
    st.error("Could not reach the weather service. Try again in a minute.")
    st.stop()
if not city:
    st.error("City not found. Check the spelling.")
    st.stop()

now = local_now(data)
windows = rain_windows(data, now, limit=limit)
left, right = st.columns(2)
left.metric(f"{city['name']}, {city.get('country', '')}", f"{data['current']['temperature_2m']} °C")
right.metric("Next rain", windows[0][0].strftime("%I %p").lstrip("0") if windows else "None likely")

hours = [(t, p) for t, p in zip(data["hourly"]["time"], data["hourly"]["precipitation_probability"])
         if t > now.isoformat()][:12]
st.bar_chart({"Hour ending": [t[11:16] if t[:10] == hours[0][0][:10] else f"Tomorrow {t[11:16]}" for t, _ in hours],
              "Chance of rain (%)": [p for _, p in hours]}, x="Hour ending", y="Chance of rain (%)")
st.caption("Weather data by [Open-Meteo.com](https://open-meteo.com/) (CC BY 4.0)")
