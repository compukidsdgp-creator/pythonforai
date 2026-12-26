import importlib.util
from pathlib import Path
import pytest
spec = importlib.util.spec_from_file_location("pfa_site", Path(__file__).with_name("site.py")); site = importlib.util.module_from_spec(spec); spec.loader.exec_module(site)
cert = lambda *n: {"subjectAltName": tuple(("DNS", x) for x in n)}


def test_certificate_names():
    ok = site.name_ok
    assert ok(cert("*.pythonforai.in"), "ftp.pythonforai.in") and ok(cert("pythonforai.in"), "pythonforai.in")
    assert ok(cert("*.prod.sin2.secureserver.net"), "ftp.pythonforai.in")
    assert not ok(cert("evil.com", "secureserver.net.evil.com"), "ftp.pythonforai.in") and not ok({}, "x.in")


def test_missing_secrets_are_named_not_shown():
    with pytest.raises(site.SiteError, match="SITE_FTP_PASSWORD$"): site.connect({"SITE_FTP_HOST": "h", "SITE_FTP_USER": "u"})


def test_code_has_no_way_to_change_the_site():
    s = Path(site.__file__).read_text()
    assert not any(w in s for w in ("STOR", "storbinary", "storlines", ".delete(", ".rename(", ".rmd(", ".mkd("))
