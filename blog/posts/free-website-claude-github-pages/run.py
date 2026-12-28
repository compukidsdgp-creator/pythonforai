# A pretend website: the files in the folder, and the links in the page.
files = ["index.html", "style.css", "Photo.JPG", "rain.png"]
links = ["style.css", "photo.jpg", "rain.png", "about.html"]

problems = 0
for link in links:
    small = [f for f in files if f.lower() == link.lower()]
    if link in files:
        print("OK   ", link)
    elif small:
        print("STOP ", link, "- did you mean", small[0] + "?")      # works on Windows, breaks on GitHub
        problems += 1
    else:
        print("STOP ", link, "- this file is missing")
        problems += 1

if "index.html" not in files:
    print("STOP  the start page must be named index.html")
    problems += 1
print("Ready to publish!" if problems == 0 else str(problems) + " thing(s) to fix")
