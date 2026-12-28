# A website in one evening

Three prompts for Claude, one check in Python, and a free home on GitHub Pages. The example is Tara Sen, who repairs old radios. **Tara is invented, the website is real:** take it and make it yours.

| Folder | What it is |
|---|---|
| `site/` | The finished website: three files, a font and an icon, under 40 KB |
| `first-try/`, `with-facts/` | What Claude gave us for the first two prompts |
| [PROMPTS.md](PROMPTS.md) | The three prompts |
| `check_site.py` | Finds what works on your laptop and breaks on GitHub |

Open `site/index.html` with a double click to see it.

## Make it yours
1. Put all the files in one folder.
2. In `index.html`, replace Tara’s name, her texts and the last line of the page.
3. Change the link `https://github.com/` to your own profile.

## Check it
```
python check_site.py site
```
It looks for a wrong start page, missing files, **big and small letters in file names**, leftover text such as “Your Name”, heavy pictures, and private details such as a phone number.

## Put it online, free
1. Make a free account on GitHub, then a new **public** repository. Name it `your-username.github.io`, with your own username in small letters.
2. “Add file”, “Upload files”. Drag in the files **from inside** `site/`, not the folder. Press “Commit changes”.
3. “Settings”, “Pages”. Source: **Deploy from a branch**. Branch: **main**, folder **/ (root)**. Save.
4. Open `https://your-username.github.io`. It can take up to 10 minutes.

To change something later, open the file on GitHub, press the pencil, edit and commit. The website follows by itself.

## Good to know
- **Not for a shop.** GitHub does not allow an online business or e-commerce site on Pages. A portfolio, a project page or a club page is fine.
- With a free account the repository must be public, so everybody can read all files and their history. Never upload a phone number, an address, a date of birth or a key.
- Limits: 1 GB for the site and about 100 GB of traffic a month ([GitHub’s page](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)).
- Claude’s free chat has a usage limit. The three prompts are small.
- The font is Jost, under the SIL Open Font License (`site/jost-LICENSE.txt`).

## Tests
`pip install -r requirements.txt`, then `pytest -q`. The tests run on Windows and Linux.

Licence: MIT
