YOUR FREE WEBSITE                                Python for AI

You type one file, 18 lines. You see every change at once. Then the page goes online, free, with GitHub Pages.

YOU NEED
  A computer with Windows, Mac or Linux, VS Code, and Python 3.9 or newer (only for the two small helpers).
  For the last part: a free GitHub account. No payment card.

BUILD
  1. Unzip this folder. In VS Code: File, Open Folder, build_it.
  2. In the folder my_site make an empty file with the name index.html, and follow the video.
  3. In VS Code right-click index.html, "Reveal in File Explorer". There double-click it: it opens in the browser. After every change: save, then press F5 in the browser.

  See it as GitHub shows it:     python serve.py          then open http://localhost:8000
  See it on your phone, at home: python serve.py phone
  Is it ready for the world?     python check_me.py       (7 of 7 means that you solved the challenge, too)
  Mac, Linux: python3 in the place of python.
  Stuck?  The finished file of every step is in the folder "steps". Copy its text into my_site/index.html.

WHAT IS IN my_site
  radio.css       the look            written by Claude, the prompt is in prompts.txt
  dial.js         the turning dial    written by Claude, the prompt is in prompts.txt
  Radio.JPG       a picture of a radio, drawn by our own program. Put your own picture in its place
  jost.woff2      the font, free to use (jost-LICENSE.txt stays beside it)

PUT IT ONLINE
  1. github.com: make an account. Then the + at the top, New repository.
     Name: your-username.github.io, with your own username, small letters. Public. Create.
  2. "uploading an existing file". Drag in everything from INSIDE my_site, not the folder. "Commit changes".
  3. Settings, Pages. "Deploy from a branch", branch main, folder / (root). Save.
  4. Open https://your-username.github.io . It can take up to 10 minutes.
  To change a word later: open the file on GitHub, press the pencil, change it, commit.

THE FIVE USUAL PROBLEMS
  1. The picture is missing online, but not at home
     Big and small letters. Radio.JPG is not radio.jpg. python check_me.py shows the line.
  2. 404 on your address
     The start page must be called index.html, and it must not lie inside another folder. Or wait 10 minutes.
  3. The browser shows the old page
     Save the file first (Ctrl + S), then F5 in the browser.
  4. The phone does not open the page
     The same Wi-Fi for both? Windows asks "Allow access?": yes, for private networks.
  5. The file is called index.html.txt
     Make it in VS Code and not in Notepad.

GOOD TO KNOW
  The repository is public: everybody can read all files and the old versions, too. No phone number, no address, no date of birth, no key.
  GitHub Pages is not for an online shop or another online business. A portfolio, a project or a club is fine.
  Limits: 1 GB for the website, about 100 GB of visitors' traffic in a month.
  "python serve.py phone" lets every device in your Wi-Fi read my_site. Use it only at home and stop it with Ctrl + C.
  Tara is invented. The website is real: take it and make it yours.
