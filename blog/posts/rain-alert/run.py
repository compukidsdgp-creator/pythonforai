from datetime import datetime, timedelta

# Chance of rain (%) for 12 hours. The first value covers 6 AM to 7 AM.
chances = [5, 5, 10, 10, 20, 25, 35, 45, 70, 85, 65, 30]
limit = 60          # try 40, then run it again

windows = []
start = datetime(2027, 2, 12, 6)
for chance in chances:
    end = start + timedelta(hours=1)
    if chance >= limit:
        if windows and windows[-1][1] == start:      # joins the last period
            windows[-1] = (windows[-1][0], end, max(windows[-1][2], chance))
        else:
            windows.append((start, end, chance))
    start = end

for a, b, top in windows:
    print(f"{a:%I %p} to {b:%I %p}: {top}% chance")
print("Take an umbrella!" if windows else "No rain likely.")
