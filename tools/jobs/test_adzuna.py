import datetime as dt
import os
import sys
from pathlib import Path

import pytest

for p in (os.environ.get("STJ", "/tmp/stj"), "/home/claude/skill-to-job"):
    if Path(p, "engine.py").exists(): sys.path.insert(0, p); break
else: pytest.skip("the engine is not here", allow_module_level=True)
sys.path.insert(0, str(Path(__file__).parent))
import adzuna as a  # noqa: E402

DAY = dt.date(2027, 1, 10)
job = lambda **k: dict(dict(title="Accounts <strong>Trainee</strong>", description="Freshers welcome. Tally and MS Excel.", company=dict(display_name="Acme"), location=dict(display_name="Kolkata, West Bengal", area=["India", "West Bengal", "Kolkata"]), created="2027-01-08T10:00:00Z", redirect_url="https://www.adzuna.in/details/1?utm_source=abc"), **k)


def test_facts_without_text_or_id():
    r = a.fact(job(), DAY)
    assert r["t"] == "Accounts Trainee" and r["c"] == ["Kolkata"] and r["l"] == 0 and r["u"].endswith("/details/1") and {"accounts", "excel"} <= set(r["k"]) and "Freshers" not in str(r)


@pytest.mark.parametrize("bad", [dict(company={}), dict(description="Pay registration fee first"), dict(description="Earn Rs 5000 daily from mobile"), dict(created="2026-11-01T00:00:00Z"), dict(title="Senior Manager"), dict(redirect_url="http://x.example/1"), dict(title="Backdoor&Fresher&&Hyderabad"), dict(title="Receptionist Female"), dict(description="Send your CV on WhatsApp")])
def test_left_out(bad): assert a.fact(job(**bad), DAY) is None


def test_welcome_does_not_overrule_years():
    assert a.fact(job(title="Accountant", description="3 years of experience needed, no freshers"), DAY) is None


def test_thirty_requests(): assert sum(p for _, p in a.ASK) == 30


def test_key_is_never_printed(capsys, monkeypatch):
    monkeypatch.setenv("ADZUNA_ID", "idididid"); monkeypatch.setenv("ADZUNA_KEY", "secretkey"); monkeypatch.setattr(a.time, "sleep", lambda s: None)
    def broken(u, **k): raise a.requests.ConnectionError(f"{u} {k}")
    assert a.ask({}, 1, broken) is None and "secretkey" not in capsys.readouterr().out
