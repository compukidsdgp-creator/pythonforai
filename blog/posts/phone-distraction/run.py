class PhoneTimer:
    def __init__(self, limit=5, grace=2):
        self.limit, self.grace = limit, grace
        self.start = self.last_seen = None
        self.nudged = False
        self.sessions = []

    def update(self, seen, now):
        if self.start is not None and now - self.last_seen > self.grace:
            self.stop()
        if seen:
            if self.start is None:
                self.start, self.nudged = now, False
            self.last_seen = now
            if not self.nudged and now - self.start >= self.limit:
                self.nudged = True
                return True
        return False

    def stop(self):
        if self.start is not None:
            self.sessions.append(self.last_seen - self.start)
        self.start = self.last_seen = None


# 1 = phone seen, 0 = not seen. Two frames per second.
frames = "11101111001111110111" + "0" * 20 + "1111"
timer = PhoneTimer(limit=5, grace=2)      # try grace=0.4, then run it again

for i, f in enumerate(frames):
    if timer.update(f == "1", i / 2):
        print(f"{i / 2:.1f} s  nudge sent: put me down!")
timer.stop()
print("Pickups:", len(timer.sessions))
print("Seconds each:", timer.sessions)
