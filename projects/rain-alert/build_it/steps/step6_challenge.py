import requests

from places import find
from send import send

city = "Kolkata"
question = find(city)
question["current"] = "temperature_2m"
question["timezone"] = "auto"
question["hourly"] = "precipitation_probability"
data = requests.get("https://api.open-meteo.com/v1/forecast", question).json()

now = data["current"]["time"]
print(city, now, data["current"]["temperature_2m"], "degrees")

today = now[:10]
wet = []
for hour, chance in zip(data["hourly"]["time"], data["hourly"]["precipitation_probability"]):
    if hour > now and hour.startswith(today) and chance >= 60:
        wet.append(hour[11:])

if wet:
    send(f"Take an umbrella! Rain in {city}: {', '.join(wet)}")
else:
    print("No rain today")
