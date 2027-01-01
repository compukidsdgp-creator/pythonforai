"""Is your website ready for the world?   python check_me.py
It reads the files in my_site. Nothing is changed and nothing is sent."""
import re
import sys
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit

from serve import look

HERE = Path(__file__).resolve().parent
LEFTOVER = r"\[your [\w ]+\]|\byour[ .]name\b|lorem ipsum|your[ .]email|john doe"
PRIVATE = {"a phone number": r"(?<![\d/=.-])(?:(?:\+|00)?91[ -]?|0)?[6-9](?:[ -]?\d){9}(?!\d)|\btel:|wa\.me/",
           "a date of birth": r"(?i)\bborn (?:on )?(?:the )?(?:\d|(?:jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)\w*\.? \d)|\bdate of birth\b|\bdob\b|जन्मतिथि",
           "a secret key": r"\b(?:sk-|ghp_|github_pat_|AIza)[\w-]{16,}"}

HINDI = str.maketrans("०१२३४५६७८९", "0123456789")
NEED_END = ("title", "h1", "h2", "p", "section", "script", "style")


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.links, self.css, self.js, self.sections, self.words = [], [], [], [], {}
        self.viewport, self.inside, self.room, self.js_last = False, None, None, False
        self.open, self.broken = [], []                          # tags that are open now, and tags without an end
        self.feed(text)
        self.close()
        self.broken += self.open

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag in NEED_END:
            if tag == "section" and "section" in self.open or self.open and self.open[-1] in ("title", "h1", "h2", "p", "script"):
                self.broken.append(self.open.pop())
            self.open.append(tag)
        if tag in ("title", "h1", "h2", "p", "script", "style"):
            self.inside = tag
        if tag == "section":
            self.room = {"id": a.get("id"), "h2": "", "p": ""}
            self.sections.append(self.room)
            self.js_last = False
        if tag == "meta" and a.get("name") == "viewport":
            self.viewport = True
        if tag == "link" and a.get("rel") == "stylesheet" and a.get("href"):
            self.css.append(a["href"])
        if tag == "script" and a.get("src"):
            self.js.append(a["src"])
            self.js_last = True
        self.links += [a[k] for k in ("href", "src") if a.get(k)]
        self.words["alt"] = self.words.get("alt", "") + " " + (a.get("alt") or "")

    def handle_endtag(self, tag):
        while tag in self.open:
            last = self.open.pop()
            if last == tag:
                break
            self.broken.append(last)
        if tag == "section":
            self.room = None
        if tag == self.inside:
            self.inside = None

    def handle_data(self, text):
        if self.inside in ("script", "style"):
            return
        self.words[self.inside] = self.words.get(self.inside, "") + text
        if self.room and self.inside in ("h2", "p"):
            self.room[self.inside] += text.strip()

    def text(self):
        return " ".join(self.words.values())


def results(site):
    """[(what, right?, hint)]"""
    site = Path(site)
    names = [p.name for p in site.iterdir()] if site.is_dir() else []
    pages = {n: Page((site / n).read_text(encoding="utf-8-sig", errors="replace")) for n in names if n.endswith(".html") and (site / n).is_file()}
    first = pages.get("index.html") or Page("")
    near = next((n for n in names if n.lower() in ("index.html", "index.htm", "index.html.txt") and n != "index.html"), "")

    missing = []
    for name, page in pages.items():
        for link in page.links:
            try:
                u = urlsplit(link)
            except ValueError:
                missing.append(f"{name}: this address is broken: {link}")
                continue
            if u.scheme == "file" or len(u.scheme) == 1 or "\\" in link:
                missing.append(f"{link} is a place on your computer. Write only the name of the file")
            elif u.path.startswith("/") and not u.netloc:
                missing.append(f"{link}: take the / at the beginning away")
            elif not u.scheme and not u.netloc and u.path:
                file, hint = look(site, urljoin("/" + name, link))
                if not file:
                    missing.append(f"{name} asks for {link}. " + (hint or "This file is not in my_site"))
    for n in names:
        if n.endswith(".css") and (site / n).is_file():
            for link in re.findall(r"url\(\s*[\"']?([^)\"']+)", (site / n).read_text(encoding="utf-8", errors="replace")):
                if not re.match(r"(?i)data:|https?:|//|#", link):
                    file, hint = look(site, urljoin("/" + n, link.strip()))
                    if not file:
                        missing.append(f"{n} asks for {link}. " + (hint or "This file is not in my_site"))
    there = lambda links, end: any("//" not in x and x.split("?")[0].endswith(end) and look(site, urljoin("/index.html", x))[0] for x in links)

    bad = [] if first.viewport else ['<meta name="viewport" content="width=device-width"> is missing, so the page is tiny on a phone']
    for name, page in pages.items():
        raw = unescape((site / name).read_text(encoding="utf-8-sig", errors="replace")).translate(HINDI)        # also what stands in comments and scripts
        bad += [f"{name}: a <{tag}> has no end. Write </{tag}>" for tag in dict.fromkeys(page.broken)]
        if m := re.search(LEFTOVER, page.text(), re.I):
            bad.append(f"{name}: “{m[0]}” is still there")
        bad += [f"{name}: it looks like {what}. Everybody can read this page" for what, rx in PRIVATE.items() if re.search(rx, raw)]
    for n in names:
        if n.endswith((".js", ".css", ".txt")) and (site / n).is_file() and re.search(PRIVATE["a secret key"], (site / n).read_text(encoding="utf-8", errors="replace")):
            bad.append(f"{n}: it looks like a secret key. Everybody can read this file")

    full = [s for s in first.sections if s["id"] and s["h2"] and s["p"]]
    to = lambda page: [x.split("#")[0].split("?")[0].removeprefix("./") for x in page.links]
    second = [n for n, p in pages.items() if n != "index.html" and n in to(first) and "index.html" in to(p) and (p.words.get("h1") or "").strip()]
    return [
        ("The page has a name and opens", bool((first.words.get("title") or "").strip() and (first.words.get("h1") or "").strip()),
         f"The file must be called index.html, not {near}" if near else "In my_site/index.html: a <title> and a <h1>"),
        ("Two things about you", len(full) >= 2, 'Each in <section id="..."> with a <h2> and a <p>. Each section also needs its end: </section>'),
        ("It has a look", there(first.css, ".css"), '<link rel="stylesheet" href="radio.css">   Is the file in my_site?'),
        ("The dial turns", there(first.js, ".js") and "script" not in first.broken and first.js_last, '<script src="dial.js"></script> as the last line, below all sections'),
        ("GitHub will find every file", bool(pages.get("index.html")) and not missing, "\n            ".join(missing[:4]) or "First make index.html"),
        ("Nothing private, nothing forgotten", bool(pages.get("index.html")) and not bad, "\n            ".join(bad[:4]) or "First make index.html"),
        ("CHALLENGE: a second page, there and back", bool(second), "A file contact.html in my_site with a <h1>. index.html links to it, and it links back to index.html"),
    ]


def main(site=HERE / "my_site"):
    print("\n  Checking your website\n")
    good, done = 0, []
    for what, right, hint in results(site):
        good += bool(right)
        done.append(bool(right))
        print(f"  [{'x' if right else ' '}] {what}" + ("" if right else f"\n      HINT: {hint}"))
    print(f"\n  {good} of 7." + (" Ready for GitHub." if all(done[:6]) else " Repair the empty boxes first.") + (" With two pages!" if good == 7 else "") + "\n")
    return 0 if all(done[:6]) else 1


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.exit(main(*sys.argv[1:2]))
