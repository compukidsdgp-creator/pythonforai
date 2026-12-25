import os

import cv2
import ultralytics

import nudge
from detector import look, phone_in_use
from timer import PhoneTimer

BUS = os.path.join(os.path.dirname(ultralytics.__file__), "assets", "bus.jpg")   # sample photo: people, no phone


def test_photo_without_phone():
    boxed, phone = look(cv2.imread(BUS))
    assert boxed.shape[2] == 3 and phone is False


def test_phone_must_be_with_a_person():
    person = [0, 0, 100, 100]
    assert phone_in_use([person], [[40, 40, 60, 60]])
    assert not phone_in_use([person], [[140, 40, 160, 60]])
    assert not phone_in_use([], [[40, 40, 60, 60]])


def test_nudges_once_per_session():
    t = PhoneTimer(limit=10, grace=2)
    assert [s for s in range(0, 31) if t.update(True, s)] == [10]


def test_short_flicker_does_not_reset():
    t = PhoneTimer(limit=10, grace=2)
    nudges = [s for s in range(0, 12) if t.update(s % 2 == 0, s)]   # the model misses every second frame
    assert nudges == [10] and t.pickups == 1


def test_real_pickups_are_counted():
    t = PhoneTimer(limit=10, grace=2)
    for s in range(0, 5):
        t.update(True, s)
    for s in range(5, 20):
        t.update(False, s)
    for s in range(20, 24):
        t.update(True, s)
    t.stop()
    assert t.pickups == 2 and t.total == 4 + 3


def test_send_text_never_raises(monkeypatch):
    def boom(*a, **k):
        raise nudge.requests.ConnectionError("offline")
    monkeypatch.setattr(nudge.requests, "post", boom)
    assert nudge.send_text("TOKEN", "1", "hi") is False
