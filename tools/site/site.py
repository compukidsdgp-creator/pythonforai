"""Read-only connection to the website on GoDaddy, over encrypted FTP. Standard library only.

    python3 tools/site/site.py reach                 can this computer reach the server? (no login)
    python3 tools/site/site.py originals <folder>    download the public pages, styles and scripts
    python3 tools/site/site.py backup <file.zip>     download every website file into one zip

Needs env SITE_FTP_HOST, SITE_FTP_USER, SITE_FTP_PASSWORD. It only lists and downloads: it never uploads, renames or deletes.
The login is sent only after the server's certificate is checked. File names are not printed, because this repo's logs are public."""
import ftplib, io, os, posixpath, socket, ssl, sys, zipfile

KEYS = ("SITE_FTP_HOST", "SITE_FTP_USER", "SITE_FTP_PASSWORD")
HOSTING = ".secureserver.net"          # GoDaddy's own servers present this name instead of the website's
SITE = "pythonforai.in"
LIMIT = 500 * 1024 * 1024


class SiteError(Exception):
    pass


class FTPS(ftplib.FTP_TLS):
    def ntransfercmd(self, cmd, rest=None):      # many servers want the file connection to reuse the login's TLS session
        conn, size = ftplib.FTP.ntransfercmd(self, cmd, rest)
        if self._prot_p:
            conn = self.context.wrap_socket(conn, server_hostname=self.host, session=self.sock.session)
        return conn, size


def name_ok(cert, host):
    names = [v.lower() for k, v in cert.get("subjectAltName", ()) if k == "DNS"]
    fits = lambda n: n == host or (n.startswith("*.") and host.split(".", 1)[-1] == n[2:])
    return any(fits(n) or n.endswith(HOSTING) for n in names)


def connect(env=os.environ, context=None, port=21, tries=3):
    miss = [k for k in KEYS if not env.get(k, "").strip()]
    if miss:
        raise SiteError("these secrets are missing: " + ", ".join(miss))
    host, user, pw = (env[k].strip() for k in KEYS)
    host = host.lower().removeprefix("ftp://").removeprefix("ftps://").strip("/")
    try:
        socket.getaddrinfo(host, port)
    except socket.gaierror:                      # cPanel suggests ftp.<domain>, which has no DNS entry here
        host = SITE
    ctx = context or ssl.create_default_context()
    ctx.check_hostname = False                   # the name is checked just below, so GoDaddy's own server name is accepted too
    f = FTPS(context=ctx, timeout=60)
    try:
        f.connect(host, port)
        f.auth()
    except ssl.SSLCertVerificationError:
        raise SiteError("the server's security certificate could not be verified, so the login was not sent") from None
    except socket.gaierror:
        raise SiteError("the address in SITE_FTP_HOST does not exist") from None
    except TimeoutError:                         # GoDaddy sometimes ignores the first try from a new address
        if tries > 1:
            return connect(env, context, port, tries - 1)
        raise SiteError("the server did not answer in 60 seconds: it may be blocking this computer") from None
    except (OSError, EOFError, ftplib.Error) as e:
        raise SiteError(f"could not open an encrypted connection ({type(e).__name__})") from None
    if not name_ok(f.sock.getpeercert(), host):
        raise SiteError("the server's certificate belongs to someone else, so the login was not sent")
    try:
        f.login(user, pw, secure=False)          # already encrypted by auth() above
        f.prot_p()
    except ftplib.Error:
        raise SiteError("the login was refused: check SITE_FTP_USER and SITE_FTP_PASSWORD") from None
    return f


def reach(env=os.environ):
    """Can this computer reach the website and the FTP server at all? No login is sent."""
    for label, host in (("website address", "pythonforai.in"), ("SITE_FTP_HOST", env.get("SITE_FTP_HOST", "").strip())):
        for port in (443, 21):
            try:
                socket.create_connection((host, port), 20).close(); res = "answers"
            except socket.gaierror: res = "address does not exist"
            except TimeoutError: res = "no answer in 20 seconds"
            except OSError as e: res = type(e).__name__
            print(f"{label}, port {port}: {res}")


def walk(f, folder=""):
    """Every file under the login's folder, as (path, size)."""
    for name, facts in list(f.mlsd(folder or ".", facts=["type", "size"])):
        kind = facts.get("type", "").lower()
        if name in (".", "..") or kind in ("cdir", "pdir") or "/" in name:
            continue
        path = posixpath.join(folder, name)
        if kind == "dir":
            yield from walk(f, path)
        elif kind == "file":
            yield path, int(facts.get("size", 0))


def backup(f, out):
    files = list(walk(f))
    total = sum(s for _, s in files)
    if total > LIMIT:
        raise SiteError(f"the website is {total // 1048576} MB, more than this backup allows")
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for path, size in files:
            b = io.BytesIO()
            f.retrbinary("RETR " + path, b.write)
            if b.tell() != size:
                raise SiteError("a file changed or was cut short while downloading, so the backup was stopped")
            z.writestr(path, b.getvalue())
    return files, total


PUBLIC = """index blog post portfolio cheatsheet demo interview privacy python-vs roadmap salary sandbox terms tools""".split()
FILES = [p + ".html" for p in PUBLIC] + ["sitemap.xml", "robots.txt", "assets/css/main.css", "assets/css/shared.css", "assets/js/main.js", "assets/js/nav.js", "assets/data/blogs.json",
         "assets/images/og-cover.jpg", "logo.png", "favicon.ico", "favicon-32x32.png", "apple-touch-icon.png", "site.webmanifest"]


def originals(f, folder):
    """The pages, styles and scripts every visitor already receives, as the owner uploaded them."""
    for name in FILES:
        b = io.BytesIO()
        try:
            f.retrbinary("RETR " + name, b.write)
        except ftplib.error_perm:
            print(name, "is not there"); continue
        out = os.path.join(folder, name); os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        with open(out, "wb") as o:
            o.write(b.getvalue())


def main(argv):
    if argv == ["reach"]:
        return reach()
    if len(argv) == 2 and argv[0] == "originals":
        f = connect(); originals(f, argv[1]); f.quit(); return
    if len(argv) != 2 or argv[0] != "backup":
        raise SiteError("usage: site.py backup <file.zip>")
    f = connect()
    print("Connected, encrypted")
    files, total = backup(f, argv[1])
    f.quit()
    have = {p for p, _ in files}
    print(f"Backed up {len(files)} files, {total / 1048576:.1f} MB")
    for p in ("index.html", "blog.html", "portfolio.html"):
        print(f"{p}: {'found' if p in have else 'NOT in this folder'}")
    if "index.html" not in have:
        raise SiteError("this login does not open the website folder: its directory should be public_html")


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except SiteError as e:
        sys.exit(f"Website check: {e}")
    except (OSError, EOFError, ftplib.Error) as e:
        sys.exit(f"Website check: the connection stopped ({type(e).__name__})")
