import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import drive as d


def fake(existing):
    calls = []

    def req(url, tok=None, data=None, method=None, headers=None):
        calls.append((method or "GET", url))
        if method == "PUT":
            return {}, {}
        if "uploadType" in url:
            return {}, {"Location": "https://up"}
        if method == "POST":
            return {"id": "F"}, {}
        if "in+parents" in url:
            return {"files": existing}, {}
        return {"files": [{"id": "F", "name": d.FOLDER}] if existing else []}, {}
    return req, calls


def test_new_then_replace(tmp_path):
    f = tmp_path / "a.mp4"
    f.write_bytes(b"x")
    req, calls = fake([])
    assert d.upload(f, "v.mp4", "T", req) is False and calls[-2][0] == "POST" and calls[-1][0] == "PUT"
    req, calls = fake([{"id": "9", "name": "v.mp4", "webViewLink": "https://drive.google.com/x"}])
    assert d.upload(f, "v.mp4", "T", req) is True and calls[-2][0] == "PATCH" and "/9?" in calls[-2][1]
    assert d.listing("T", req) == {"v.mp4": "https://drive.google.com/x"}


def test_never_touches_sharing():
    assert "permissions" not in Path(d.__file__).read_text()
