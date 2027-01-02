# One invented day: the hour, and the chance of rain in percent.
day = {"06:00": 90, "09:00": 10, "12:00": 35, "13:00": 59, "14:00": 60, "15:00": 85, "18:00": 20}
now = "08:00"            # try "14:30", then run it again
LIMIT = 60               # try 30

wet = []
for hour, chance in day.items():
    rain = hour > now and chance >= LIMIT
    why = "rain" if rain else "over" if hour <= now else "not enough"
    print(f"{hour}  {chance:3}%  {'#' * (chance // 5):<18} {why}")
    if rain:
        wet.append(hour)

print()
print(f"Take an umbrella! Rain at {wet[0]}" if wet else "No rain today")
