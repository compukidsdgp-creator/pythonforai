from datetime import datetime, timedelta

import check
import weather
from weather import message, rain_windows


def data(chances, start="2027-02-12T00:00"):
    t0 = datetime.fromisoformat(start)
    return {"hourly": {"time": [(t0 + timedelta(hours=i)).strftime("%Y-%m-%dT%H:%M") for i in range(len(chances))],
                       "precipitation_probability": chances}}


NOW = datetime(2027, 2, 12, 6, 30)


def test_rainy_hours_join_into_one_window():
    d = data([0] * 15 + [70, 85, 60] + [0] * 6)                 # values labelled 15:00, 16:00, 17:00
    assert rain_windows(d, NOW) == [(datetime(2027, 2, 12, 14), datetime(2027, 2, 12, 17), 85)]


def test_past_far_and_low_chances_are_ignored():
    d = data([90] * 6 + [0] * 9 + [59] + [0] * 6 + [95, 95])    # early morning, 59%, and late night
    assert rain_windows(d, NOW) == []


def test_missing_values_do_not_crash():
    assert rain_windows(data([None] * 24), NOW) == []


def test_city_time_not_server_time(monkeypatch):
    a, b = (weather.local_now({"utc_offset_seconds": s}) for s in (0, 19800))
    assert timedelta(hours=5, minutes=29) < b - a < timedelta(hours=5, minutes=31)


def test_message_text():
    m = message("Kolkata", [(datetime(2027, 2, 12, 14), datetime(2027, 2, 12, 17), 85)])
    assert "2 PM to 5 PM: 85% chance" in m


def test_button_sends_even_on_a_dry_day(monkeypatch):
    sent = []
    monkeypatch.setattr(check, "find_city", lambda n: {"name": n, "latitude": 1, "longitude": 1})
    monkeypatch.setattr(check, "get_forecast", lambda a, b: dict(data([0] * 48), utc_offset_seconds=0))
    monkeypatch.setattr(check, "send_text", lambda t, c, m: sent.append(m) or True)
    monkeypatch.setenv("GITHUB_EVENT_NAME", "schedule")
    assert check.main() is None and sent == []
    monkeypatch.setenv("GITHUB_EVENT_NAME", "workflow_dispatch")
    assert check.main() is None and sent[0].startswith("Test OK")


def test_send_text_never_raises(monkeypatch):
    def boom(*a, **k):
        raise check.requests.ConnectionError("offline")
    monkeypatch.setattr(check.requests, "post", boom)
    assert check.send_text("TOKEN", "1", "hi") is False
