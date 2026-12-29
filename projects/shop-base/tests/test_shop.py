import sqlite3
import sys
import threading
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import shop


@pytest.fixture
def con(tmp_path):
    c = shop.connect(path=tmp_path / "shop.db")
    yield c
    c.close()


@pytest.mark.parametrize("typed,want", [("98765 43210", "9876543210"), ("+91-98765-43210", "9876543210"), ("098765 43210", "9876543210"), ("919876543210", "9876543210"),
                                        ("12345", None), ("5876543210", None), ("98765432101", None), ("", None), (None, None), ("call me", None)])
def test_phone(typed, want):
    assert shop.phone(typed) == want


@pytest.mark.parametrize("typed,want", [(" Asha@Example.com ", "asha@example.com"), ("a.b+c@mail.co.in", "a.b+c@mail.co.in"), ("asha@", None), ("asha@example", None), ("a..b@example.com", None),
                                        ("a@example.com\nBcc: x@y.com", None), ("a@example.com, b@example.com", None), ("", None)])
def test_email(typed, want):
    assert shop.email(typed) == want


def test_the_same_person_is_one_customer(con):
    a = shop.customer(con, "Asha", "9876543210", "asha@example.com")
    assert shop.customer(con, "Asha D", "9876543210", "asha@example.com") == a == shop.customer(con, "Asha", tel="9876543210") == shop.customer(con, "Asha", mail="asha@example.com")
    assert shop.customer(con, "Ravi", mail="ravi@example.com") != a


def test_one_phone_two_people(con):
    wife = shop.customer(con, "Sunita Devi", tel="9000000005")
    assert shop.customer(con, "Rakesh Devi", tel="9000000005") != wife == shop.customer(con, "sunita", tel="9000000005")


def test_a_stranger_with_her_number_does_not_become_her(con):
    a = shop.customer(con, "Asha", tel="9876543210")
    m = shop.customer(con, "Mallory", "9876543210", "mallory@example.com")
    assert m != a and shop.customer(con, "Asha", tel="9876543210") == a
    assert con.execute("SELECT email FROM customers WHERE id = ?", (a,)).fetchone()[0] is None


def test_the_file_does_not_depend_on_the_folder(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    assert shop.FILE.is_absolute() or "SHOP_DB" in shop.os.environ


def test_a_message_is_sent_once(con):
    a = shop.customer(con, "Asha", tel="9876543210")
    add = "INSERT INTO messages (customer_id, channel, body, status, once, created) VALUES (?, 'email', 'x', 'sent', 'reply-1', ?)"
    con.execute(add, (a, shop.now()))
    with pytest.raises(sqlite3.IntegrityError):
        con.execute(add, (a, shop.now()))


def test_extra_tables_and_old_data_stay(tmp_path):
    f = tmp_path / "shop.db"
    c = shop.connect(path=f)
    shop.customer(c, "Asha", tel="9876543210")
    c.commit()
    c.close()
    c = shop.connect("CREATE TABLE IF NOT EXISTS extra (id INTEGER PRIMARY KEY);", f)
    assert c.execute("SELECT count(*) FROM customers").fetchone()[0] == 1 and not c.execute("SELECT * FROM extra").fetchall()


def test_many_writers_at_once(tmp_path):
    f = tmp_path / "shop.db"
    shop.connect(path=f).close()

    def work(i):
        c = shop.connect(path=f)
        with c:
            shop.log(c, "test", True, i)
        c.close()
    T = [threading.Thread(target=work, args=(i,)) for i in range(20)]
    [t.start() for t in T], [t.join() for t in T]
    assert shop.connect(path=f).execute("SELECT count(*) FROM job_log").fetchone()[0] == 20


def test_every_part_has_the_same_shop_file():
    here = (ROOT / "shop.py").read_text(encoding="utf-8")
    copies = [p for p in ROOT.parent.glob("*/shop.py") if p.parent != ROOT]
    assert all(p.read_text(encoding="utf-8") == here for p in copies), copies
