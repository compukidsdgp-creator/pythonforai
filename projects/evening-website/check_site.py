"""Check a small website before it goes live on GitHub Pages.
    python check_site.py site
Finds the things that work on your laptop and break on GitHub, and private details that should not be public."""
import os, re, sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

BIG = 500 * 1024                                     # a picture over 500 KB is slow on a phone
LEFTOVER = r"\[?your[ .]?name\]?|lorem ipsum|project one|your\.email|goes here|john doe"
PRIVATE = {"a phone number": r"(?<![\w.])(?:\+\d{1,3}[ -]?)?(?:\d[ -]?){10}(?![\w.])", "a date of birth": r"(?i)\b(?:born on|date of birth|dob)\b", "a secret key": r"\b(?:sk-|ghp_|github_pat_|AIza)[\w-]{16,}"}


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
        self.links += [a[k] for k in ("href", "src") if a.get(k)]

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
        for link in page.links:
            u = urlsplit(link)
            if u.scheme or u.netloc or not u.path: continue
            if u.path.startswith("/"): out.append(("LOOK", f"{where}: {link} starts with /. It breaks if the site lives in a folder like name.github.io/my-site")); continue
            target = file.parent / unquote(u.path); ok, close = same_letters(root, target / "index.html" if u.path.endswith("/") else target)
            if not ok: out.append(("STOP", f"{where}: {link} is missing" + (f". Did you mean {close}? Big and small letters count" if close else "")))
        for need, why in (("title", "no <title>, so the browser tab has no name"), ("viewport", "no viewport line, so it is tiny on a phone"), ("lang", "no language in <html>")):
            if need not in page.has: out.append(("LOOK", f"{where}: {why}"))
        if page.no_alt: out.append(("LOOK", f"{where}: {page.no_alt} picture(s) without a description (alt)"))
        text = " ".join(page.words)
        if m := re.search(LEFTOVER, text, re.I): out.append(("STOP", f"{where}: “{m[0]}” is still there"))
        for name, rx in PRIVATE.items():
            if re.search(rx, file.read_text(encoding="utf-8", errors="replace") if name == "a secret key" else text): out.append(("STOP", f"{where}: it looks like {name}. Everybody can read this page"))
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
