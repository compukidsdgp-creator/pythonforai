import subprocess, sys
from pathlib import Path
import pytest
ROOT = Path(__file__).resolve().parents[1]; sys.path.insert(0, str(ROOT))
from check_site import check, same_letters, size
HEAD = '<html lang="en"><head><title>x</title><meta name="viewport" content="w"></head><body>'


def site(tmp_path, body="Hello", name="index.html", **files):
    (tmp_path / name).write_text(HEAD + body + "</body></html>", encoding="utf-8")
    for n, b in files.items(): f = tmp_path / n.replace("__", "/").replace("_dot_", "."); f.parent.mkdir(exist_ok=True); f.write_bytes(b)
    return check(tmp_path)


def test_our_three_versions():
    assert check(ROOT / "site") == [] and size(ROOT / "site") < 60
    assert [l for l, _ in check(ROOT / "first-try")] == ["STOP"] and "still there" in check(ROOT / "first-try")[0][1] and check(ROOT / "with-facts") == []


def test_start_page_name(tmp_path): assert site(tmp_path, name="Index.html") == [("STOP", "The start page must be named index.html, not Index.html")]


def test_big_and_small_letters(tmp_path):
    out = site(tmp_path, '<img src="photo.jpg" alt="me">', Photo_dot_JPG=b"x"); assert out[0][0] == "STOP" and "Did you mean Photo.JPG?" in out[0][1]


@pytest.mark.parametrize("body, word", [('<img src="cat.png" alt="">', "is missing"), ('<a href="/about.html">a</a>', "starts with /"), ('<img src="https://x.org/a.png">', "without a description"),
    ("Call +91 98765 43210", "phone number"), ("Call 9876543210 now", "phone number"), ("Born on 3 May", "date of birth"), ("Hi, I'm [Your Name]", "still there"), ("<script>k='ghp_abcdefghijklmnop1234'</script>", "secret key"), ('<a href="../x.html">x</a>', "is missing")])
def test_problems(tmp_path, body, word): assert any(word in t for _, t in site(tmp_path, body))


@pytest.mark.parametrize("body", ["Seven of 11 radios play again since 2026.", '<a href="#me">me</a><a href="mailto:a@b.org">m</a>', '<a href="docs/">d</a>', '<a href="docs/my%20page.html?x=1#y">d</a>', "<style>.a{width:1234567890px}</style>"])
def test_no_false_alarm(tmp_path, body):
    (tmp_path / "docs").mkdir(); page = (HEAD + "</body></html>").encode(); (tmp_path / "docs/index.html").write_bytes(page); (tmp_path / "docs/my page.html").write_bytes(page); assert site(tmp_path, body) == []


def test_heavy_picture_and_missing_lines(tmp_path):
    (tmp_path / "index.html").write_text("<html><body>x</body></html>"); (tmp_path / "a.jpg").write_bytes(b"x" * 900_000); t = " ".join(x for _, x in check(tmp_path)); assert all(w in t for w in ("0.9 MB", "no <title>", "viewport", "no language"))


def test_command_line(tmp_path):
    run = lambda f: subprocess.run([sys.executable, ROOT / "check_site.py", f], capture_output=True, text=True, encoding="utf-8", env={"PYTHONIOENCODING": "utf-8", "SYSTEMROOT": __import__("os").environ.get("SYSTEMROOT", "")})
    a, b, c = run(ROOT / "site"), run(ROOT / "first-try"), run(tmp_path / "nothing"); assert a.returncode == 0 and "Ready to publish" in a.stdout and b.returncode == 1 and "1 thing(s) to fix" in b.stdout and c.returncode == 1
