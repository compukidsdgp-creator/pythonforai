import requests

from places import find

city = "Kolkata"
question = find(city)
question["current"] = "temperature_2m"
data = requests.get("https://api.open-meteo.com/v1/forecast", question).json()

now = data["current"]["time"]
print(city, now, data["current"]["temperature_2m"], "degrees")
