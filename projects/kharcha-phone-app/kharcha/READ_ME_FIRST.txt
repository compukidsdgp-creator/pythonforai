BUILD YOUR OWN APP, ONLY WITH AN ANDROID PHONE
The video shows every step. You need no laptop, no new account and no internet after the download.

1. Install the free editor Acode (Play Store or F-Droid).
2. Unzip this file: open your Files app, tap the ZIP, then Extract.
3. In Acode: Settings, Editor Settings: Live autocompletion OFF (it writes its own words into your lines), Text wrap ON.
4. Open folder, +, Add path, Select folder. Choose this folder, then Use this folder, Allow, OK. Open the folder and tap the round tick.
5. Make a new file with the name index.html and type the steps from the video.
6. Save (the disk sign), then press play. You see your app.
7. Your own icon: leave Acode open. In Chrome open 127.0.0.1:8158/index.html, then the three dots, Install app (or Add to Home screen).

WHAT IS IN THE FOLDER
index.html         your file, you make it yourself
style.css          the look, written by an AI (see ask_the_ai.txt)
app.js, sw.js,
manifest.json,
icon.png           name, icon, and "opens without internet"
check_me.html      tests YOUR file: open it in Acode, then HOLD the play sign
steps/             the finished file after every step

IT DOES NOT WORK?
- The button does nothing: a bracket or a quote is missing. Compare with the file in steps/.
- 04025 instead of 65: the word Number( ) is missing in add().
- FileList, or an extra "add" in a line: switch off Live autocompletion and repair the line.
- NaN: check the spelling of amount.value
- </h1> or </button> stands there twice: the editor writes the closing part itself. Delete the second one.
- I see the old page: save the file, then press play again.
- "This site can't be reached" in Chrome: open Acode, press play once, then try again.

iPhone: Acode is only for Android. The finished app also runs in Safari when the folder is on a website.
