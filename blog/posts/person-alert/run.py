class Cooldown:
    """Allow one alert, then stay quiet for `seconds`."""

    def __init__(self, seconds):
        self.seconds, self.last = seconds, -seconds

    def ready(self, now):
        if now - self.last >= self.seconds:
            self.last = now
            return True
        return False


# When a person is in view, in seconds from the start
visits = [(5, 95), (150, 155)]
cool = Cooldown(60)      # try 10, then run it again

sent = 0
for now in range(0, 180):
    in_view = any(a <= now < b for a, b in visits)
    if in_view and cool.ready(now):
        sent += 1
        print(f"{now // 60}:{now % 60:02d}  photo sent")
print(sent, "photos in 3 minutes")
