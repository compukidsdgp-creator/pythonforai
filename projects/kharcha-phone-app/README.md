# Kharcha: an expense app made with a phone, a free AI chat and GitHub

Type an amount, tap a category, and see today's and this month's total. It gets its own icon, opens without internet, and keeps your entries on your phone.

You need a phone with a browser, a free account with any AI chat, and a free GitHub account. No laptop, no app store, no server and no API key.

## Make your own
1. Send prompt 1 from [`prompts.md`](prompts.md) to an AI chat, or use the finished files in `app/`.
2. On github.com in your phone's browser, make a **public** repository, for example `kharcha`.
3. Add a new file called `index.html`, paste the code and commit. Do the same for `sw.js`, `manifest.webmanifest` and `icon.svg`. The names must be exactly these.
4. Open Settings, Pages, choose **Deploy from a branch**, then `main` and `/ (root)`, and save. The link is ready after a few minutes: `https://<your name>.github.io/kharcha/`
5. Open the link. Android: Chrome menu, **Add to Home screen**, **Install** (some phones show **Install app** directly). iPhone: Safari, Share, **Add to Home Screen**, with **Open as Web App** switched on.

A button is missing on the small screen? Turn on "Desktop site" in the browser menu.

## Good to know
- **Your entries are only on your phone.** They are not on GitHub and nobody else can see them. If you clear the browser's data or lose the phone, they are gone, so tap **Backup** now and then and keep the file somewhere safe. **Restore** brings them back.
- **On an iPhone, start from the icon.** The app on the home screen keeps its own entries, separate from Safari.
- **You changed the code, but the phone shows the old app?** The saved copy opens first and the new one is fetched behind it. Close the app and open it once more.
- **The code is public** in a free GitHub Pages repository. Never put passwords or private data in it.
- AI makes mistakes. Compare the total with your own sum once before you rely on it.

## Tests
`pip install -r requirements.txt`, `playwright install chromium`, then `pytest -q`. Python opens the app on an Android-size and an iPhone-size screen, adds and deletes entries, turns the internet off, updates the app, and tests backup and restore: 10 checks on 2 screens. This is Chrome in phone size, not a real phone.

Licence: MIT
