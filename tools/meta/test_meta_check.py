import copy, io, urllib.error
import pytest
import meta_check as m

GOOD = {
    "debug_token": {"data": {"is_valid": True, "expires_at": 0, "scopes": m.NEEDED + m.LATER}},
    "me/accounts": {"data": [{"id": m.PAGE_IDS[0], "name": "Any name", "tasks": ["CREATE_CONTENT"],
                              "instagram_business_account": {"id": "9", "username": m.IG_HANDLE}}]},
    "9/content_publishing_limit": {"data": [{"quota_usage": 0, "config": {"quota_total": 100}}]},
}


def run(change=lambda d: None):
    d = copy.deepcopy(GOOD)
    change(d)
    return m.check("T", fetch=lambda path, token, **k: d[path], now=0)


def test_good():
    assert run()[0] == []


@pytest.mark.parametrize("change,word", [
    (lambda d: d["debug_token"]["data"].update(is_valid=False), "not valid"),
    (lambda d: d["debug_token"]["data"].update(expires_at=3 * 86400), "expires in 3"),
    (lambda d: d["debug_token"]["data"].update(scopes=[]), "Missing permissions"),
    (lambda d: d["me/accounts"].update(data=[]), "not assigned"),
    (lambda d: d["me/accounts"]["data"].append({"id": "2", "name": "Other"}), "1 other Page"),
    (lambda d: d["me/accounts"]["data"][0].update(tasks=[]), "cannot create content"),
    (lambda d: d["me/accounts"]["data"][0].pop("instagram_business_account"), "No professional"),
    (lambda d: d["me/accounts"]["data"][0]["instagram_business_account"].update(username="x"), "is not @"),
])
def test_problems(change, word):
    assert any(word in p for p in run(change)[0])


def test_error_never_shows_token(monkeypatch):
    def boom(req, timeout):
        raise urllib.error.HTTPError(req.full_url, 400, "bad", {}, io.BytesIO(b'{"error":{"code":190,"message":"SECRET"}}'))
    monkeypatch.setattr(m.urllib.request, "urlopen", boom)
    with pytest.raises(m.MetaError) as e:
        m.get("debug_token", "SECRET", input_token="SECRET")
    assert "SECRET" not in str(e.value) and "190" in str(e.value)
