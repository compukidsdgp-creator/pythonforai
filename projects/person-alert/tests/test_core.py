import os
import time

import cv2
import ultralytics

import alert
from detector import Cooldown, find_people, to_jpg

BUS = os.path.join(os.path.dirname(ultralytics.__file__), "assets", "bus.jpg")   # sample photo shipped with ultralytics


def test_finds_people():
    boxed, people = find_people(cv2.imread(BUS))
    assert people >= 1 and boxed.shape[2] == 3


def test_cooldown():
    c = Cooldown(1)
    assert c.ready() and not c.ready()
    time.sleep(1.1)
    assert c.ready()


def test_send_photo_never_raises(monkeypatch):
    def boom(*a, **k):
        raise alert.requests.ConnectionError("offline")
    monkeypatch.setattr(alert.requests, "post", boom)
    assert alert.send_photo("TOKEN", "1", to_jpg(cv2.imread(BUS)), "test") is False
