import datetime as dt
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import engine as e  # noqa: E402

DAY = dt.date(2027, 1, 10)
job = lambda t="Data Analyst", p="Bengaluru, India", d="2027-01-01T10:00:00Z", u="https://x.example/1", text="", c="Acme": (t, p, d, u, text, c)


def test_only_india():
    assert e.places("Pune, India") == ["Pune"] and e.places("Remote - India") == ["Remote"]
    for p in ("Indianapolis, Indiana", "Genoa, Italy", "Remote - US", "Delhiville"): assert e.places(p) is None, p


def test_levels_are_never_easier_than_the_text():
    assert e.level("Marketing Intern", "")[0] == 0
    assert e.level("Software Engineer", "1+ years experience with Go. 5+ years of experience in software")[0] == 3
    assert e.level("Senior Analyst", "")[0] == 4
    assert e.level("Analyst", "We need good people") == (1, None)
    assert e.level("Graduate Engineer Trainee", "0-1 years of experience")[0] == 0
    assert e.level("Program Manager, Graduate Hiring", "")[0] == 4
    assert e.level("Support Associate", "0-1 years of experience") == (0, 0)


def test_row_takes_facts_only():
    r = e.row(job(text="<p>SQL, Python &amp; excellent communication skills. We excel at react to change.</p>"), DAY)
    assert r["s"] == "data" and {"sql", "python", "communication"} <= set(r["k"]) and "react" not in r["k"] and set(r) == set("tcdulysk")
    assert e.row(job(u="javascript:alert(1)"), DAY) is None and e.row(job(d="2025-01-01"), DAY) is None


def test_silent_board_keeps_three_days_then_goes():
    old = {"lever:a": dict(name="A", ok="2027-01-08", rows=[1])}
    assert "lever:a" in e.merge([(("lever", "a"), None)], old, DAY)
    assert not e.merge([(("lever", "a"), None)], old, dt.date(2027, 1, 12))
    assert not e.merge([(("lever", "a"), [])], old, DAY)


def test_same_company_once_and_no_doubles():
    m = e.merge([(("lever", "a"), [job(c="Acme")]), (("greenhouse", "b"), [job(c="Acme"), job(c="Acme"), job(t="Tester", c="Acme")])], {}, DAY)
    assert list(m) == ["greenhouse:b"] and len(m["greenhouse:b"]["rows"]) == 2


def test_guard():
    v = lambda n: {"a": dict(rows=[1] * n)}
    assert e.guard(v(80), {})[0] and e.guard(v(80), v(100))[0] and not e.guard(v(60), v(100))[0] and not e.guard(v(140), v(100))[0]


def test_pack():
    p = e.pack(e.merge([(("lever", "a"), [job()])], {}, DAY), dt.datetime(2027, 1, 10, tzinfo=e.IST))
    r = p["rows"][0]
    assert p["companies"][r[1]] == "Acme" and p["cities"][r[2][0]] == "Bengaluru" and p["sectors"][r[7]] == "data"
