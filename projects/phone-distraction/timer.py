"""Turn 'phone seen / not seen' in each frame into real phone sessions."""


class PhoneTimer:
    def __init__(self, limit=10, grace=2):
        self.limit, self.grace = limit, grace     # seconds before a nudge / seconds the phone may vanish
        self.start = self.last_seen = None
        self.nudged = False
        self.sessions = []                        # finished sessions: (start time, seconds)

    def update(self, seen, now):
        """Call once per frame. Returns True once per session, when it is time to nudge."""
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
        """Close the current session, if there is one."""
        if self.start is not None:
            self.sessions.append((self.start, self.last_seen - self.start))
        self.start = self.last_seen = None

    @property
    def current(self):
        return 0 if self.start is None else self.last_seen - self.start

    @property
    def total(self):
        return sum(seconds for _, seconds in self.sessions) + self.current

    @property
    def pickups(self):
        return len(self.sessions) + (self.start is not None)
