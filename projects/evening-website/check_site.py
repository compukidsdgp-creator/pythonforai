"""Check a small website before it goes live on GitHub Pages.
    python check_site.py site
Finds the things that work on your laptop and break on GitHub, and private details that should not be public."""
import os, re, sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

BIG = 500 * 1024                                     # a picture over 500 KB is slow on a phone
LEFTOVER = r"\[your [\w ]+\]|\byour[ .]?name\b|lorem ipsum|\bproject (?:one|1)\b|your[ .]email|description of your project|john doe"
PRIVATE = {"a phone number": r"(?<!\d)(?:(?:\+|00)?91[ -]?|0)?[6-9]\d{4}[ -]?\d{5}(?!\d)|\+\d[\d ()-]{8,16}\d|\btel:|wa\.me/", "a date of birth": r"(?i)\b(?:born on|date of birth|birthday|dob)\b|जन्मतिथि|जन्मदिन", "a secret key": r"\b(?:sk-|ghp_|github_pat_|AIza)[\w-]{16,}"}


class Page(HTMLParser):
    def __init__(self):
        super().__init__(); self.links, self.no_alt, self.has, self.words, self.skip = [], 0, set(), [], 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in ("script", "style"): self.skip += 1
        if tag == "html" and a.get("lang"): self.has.add("lang")
        if tag == "meta" and a.get("name") == "viewport": self.has.add("viewport")
        if tag == "title": self.has.add("title")
        if tag == "img" and "alt" not in a: self.no_alt += 1
        self.links += [a[k] for k in ("href", "src", "poster") if a.get(k)]
        self.links += [s.split()[0] for s in (a.get("srcset") or "").split(",") if s.strip()]
        self.words += [a[k] for k in ("alt", "content") if a.get(k)]

    def handle_endtag(self, tag):
        if tag in ("script", "style"): self.skip -= 1

    def handle_data(self, text):
        if not self.skip: self.words.append(text)


def same_letters(root, file):
    """Is there a file with exactly this name? Windows says yes to photo.jpg for Photo.JPG. GitHub says no."""
    # not Path.resolve(): on Windows it quietly corrects the letters, and the mistake would stay hidden
    parts = Path(os.path.relpath(os.path.normpath(file), os.path.normpath(root))).parts
    if ".." in parts: return False, None
    here = root
    for part in parts:
        names = [p.name for p in here.iterdir()] if here.is_dir() else []
        if part not in names: return False, next((n for n in names if n.lower() == part.lower()), None)
        here = here / part
    return True, None


def check_link(root, folder, where, link):
    u = urlsplit(link)
    if u.scheme == "file" or len(u.scheme) == 1: return [("STOP", f"{where}: {link} is a file on your own computer. Nobody else can open it")]
    if u.scheme or u.netloc or not u.path: return []
    if u.path.startswith("/"): return [("LOOK", f"{where}: {link} starts with /. It breaks if the site lives in a folder like name.github.io/my-site")]
    target = folder / unquote(u.path)
    ok, close = same_letters(root, target / "index.html" if u.path.endswith("/") else target)
    if not ok: return [("STOP", f"{where}: {link} is missing" + (f". Did you mean {close}? Big and small letters count" if close else ""))]
    if any(p.startswith("_") for p in Path(unquote(u.path)).parts) and not (root / ".nojekyll").exists():
        return [("STOP", f"{where}: {link} starts with _. GitHub leaves such files out, unless you add an empty file named .nojekyll")]
    return []


def check(folder):
    """[(level, sentence)]: STOP = fix it before you publish, LOOK = please check."""
    root, out = Path(folder), []
    if not root.is_dir(): return [("STOP", f"There is no folder {folder}")]
    names = [p.name for p in root.iterdir()]
    if "index.html" not in names:
        other = next((n for n in names if n.lower() in ("index.html", "index.htm")), None)
        out.append(("STOP", f"The start page must be named index.html" + (f", not {other}" if other else "")))
    for file in sorted(p for p in root.rglob("*") if p.suffix.lower() in (".html", ".htm")):
        page, where = Page(), file.relative_to(root).as_posix(); page.feed(file.read_text(encoding="utf-8", errors="replace"))
        for link in page.links: out += check_link(root, file.parent, where, link)
        for need, why in (("title", "no <title>, so the browser tab has no name"), ("viewport", "no viewport line, so it is tiny on a phone"), ("lang", "no language in <html>")):
            if need not in page.has: out.append(("LOOK", f"{where}: {why}"))
        if page.no_alt: out.append(("LOOK", f"{where}: {page.no_alt} picture(s) without a description (alt)"))
        text = " ".join(page.words)
        if m := re.search(LEFTOVER, text, re.I): out.append(("STOP", f"{where}: “{m[0]}” is still there"))
        for name, rx in PRIVATE.items():
            if name != "a secret key" and re.search(rx, text + " " + " ".join(page.links)): out.append(("STOP", f"{where}: it looks like {name}. Everybody can read this page"))
    for file in sorted(p for p in root.rglob("*") if p.suffix.lower() in (".html", ".htm", ".css", ".js", ".json", ".txt", ".md")):
        code, where = file.read_text(encoding="utf-8", errors="replace"), file.relative_to(root).as_posix()
        if re.search(PRIVATE["a secret key"], code): out.append(("STOP", f"{where}: it looks like a secret key. Everybody can read this file"))
        if file.suffix.lower() == ".css":
            for link in re.findall(r"""url\(\s*["']?([^"')]+)""", code): out += check_link(root, file.parent, where, link.strip())
    for p in root.rglob("*"):
        if p.suffix.lower() in (".jpg", ".jpeg", ".png", ".gif", ".webp") and p.stat().st_size > BIG: out.append(("LOOK", f"{p.relative_to(root).as_posix()}: {p.stat().st_size / 1024 / 1024:.1f} MB is slow on a phone"))
    return out


def size(folder): return sum(p.stat().st_size for p in Path(folder).rglob("*") if p.is_file()) / 1024


if __name__ == "__main__":
    folder = sys.argv[1] if len(sys.argv) > 1 else "site"
    found = check(folder)
    for level, text in found: print(level, text)
    stop = sum(level == "STOP" for level, _ in found)
    print(f"{stop} thing(s) to fix before you publish." if stop else f"Ready to publish: {size(folder):.0f} KB." if Path(folder).is_dir() else "")
    sys.exit(bool(stop))
