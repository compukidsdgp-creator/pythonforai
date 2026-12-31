# Kharcha: build your own app, only with an Android phone

You type 25 lines on your phone, and an expense app stands on your home screen, with its own icon. It opens without internet, and your entries stay on your phone.

You need an Android phone, Chrome, and the free editor **Acode** (Play Store or F-Droid). No laptop, no new account, no API key.

## Build it (the video)
1. Install Acode. Download the small `make-app-on-phone.zip` from the video description (not the whole repository), tap it in your Files app and choose **Extract**.
2. In Acode: **Settings**, **Editor Settings**. Switch **Live autocompletion off**, otherwise the editor writes its own words into your lines (`list` becomes `FileList`). Switch **Text wrap** on.
3. **Open folder**, **+**, **Add path**, **Select folder**. Choose the folder `kharcha`, then **Use this folder**, **Allow**, **OK**. Open the folder and tap the round tick.
4. Open the side menu, tap the three dots of the folder, **New file**, name: `index.html`. Type the steps from the video. Stuck? The finished file of every step is in `kharcha/steps`.
5. Save with the disk sign, then press play.
6. Leave Acode open. In Chrome open `127.0.0.1:8158/index.html`, then the three dots, **Install app** (on some phones **Add to Home screen**), **Install**.
7. Open `check_me.html` in Acode and **hold** the play sign. It tests your own file: 7 of 7 means that you also solved the challenge.

Bigger letters: Editor Settings, font size 14.

| Step | What you add | What works then |
|---|---|---|
| 1 | total, field, button | your first screen |
| 2 | `add()` and `show()` | it adds up |
| 3 | the list | every entry is visible |
| 4 | `localStorage` | nothing is lost after a reload |
| 5 | `style.css` and `app.js` | it looks like an app, and opens without internet |
| Challenge | one `if` (`steps/step6_challenge.html`) | empty fields, 0 and -5 are refused |

`style.css` was written by an AI. The text for the AI chat is in `ask_the_ai.txt`. `app.js`, `sw.js`, `manifest.json` and `icon.png` give the name, the icon and the start without internet.

## If it does not work
| What you see | What helps |
|---|---|
| The button does nothing | a bracket or a quote is missing: compare with the file in `steps` |
| 04025 instead of 65 | `Number( )` is missing in `add()`, so the digits are only written side by side |
| `FileList`, or an extra `add` in a line | switch off **Live autocompletion** and repair the line |
| NaN | check the spelling of `amount.value` |
| `</h1>` stands there twice | the editor writes the closing part itself: delete the second one |
| The old page | save the file, then press play again |
| "This site can't be reached" in Chrome | open Acode, press play once, then try again |

## Good to know
- **Your entries are only on this phone, in Chrome.** If you clear Chrome's data or lose the phone, they are gone.
- **You changed something?** Open Acode, press play, then open the app from its icon once. It takes the new files while Acode is running.
- The preview in Acode and the app in Chrome keep separate entries.
- The icon is on your phone only. To give the app to friends, put the folder `kharcha` on a free website, for example GitHub Pages. Everybody then has his own entries on his own phone.
- iPhone: Acode is only for Android. The finished app also runs in Safari when it is on a website.

## Tests
`pip install -r requirements.txt`, `playwright install chromium`, then `pytest -q`: every step file, the checker, the start without internet. The whole way from the empty file to airplane mode was filmed on a real Android 14 system (31 December 2026).

Licence: MIT
