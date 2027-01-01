# pfa_phone_python: a Python app built only on the phone (design, 1 Jan 2027, 1:20 AM; nothing built yet)
Path: video 3 (UPI shield) ends with "a Python app that is built only on a phone and has its own link".
**Problem:** GitHub and Streamlit Community Cloud need a login, and we never type a password. So these pages cannot be filmed by us.
**Way out, to be tested first with ph.sh on Android:** https://edit.share.stlite.net is Streamlit inside the browser (open source, Apache 2.0, by whitphx): editor and running app on one page, no account, and a link that carries the app. The student writes and tests there, all filmed for real.
Then the lasting home: 1. github.com: new repository, file app.py, requirements.txt (streamlit); 2. share.streamlit.io: Create app, choose the repository, Deploy. These two account parts: step cards with the exact words of the official docs (docs.streamlit.io, deploy), checked again on the day; the public repository page and the running app are filmed for real.
Test first: does the editor of stlite work on a phone (typing, auto-indent, copy)? How long is the first start? Does st.session_state work, and a chart?
Lesson idea (about 20 lines): 1 title and number field, 2 button adds to a list: the list is empty after every press (**the real failure: Streamlit runs the whole file again**), 3 repair: st.session_state, 4 total and bar chart, 5 own link, 6 GitHub and the cloud.
Honest: entries live only as long as the page is open; files in the free cloud are not kept. One picture: when Python and Streamlit, when the JavaScript app of video 2.
Needs the owner once (2 minutes): press "Create app" for our finished repository in his Streamlit account, so that the live link in the video is ours. Until then the stlite link is the live link.

**Tested on Android 14, 1 Jan, 1:45 AM:** edit.share.stlite.net opens without an account, but it is hard on a phone: a computer editor (Monaco) in half a screen, sample files that must be deleted first, a donation button over the code, tapping does not open the keyboard at once.
**Decision:** a small page of our own, "Python App Pad" (website/python-app-pad.html): a large plain text field, buttons Run, Code/App, Copy, Share link, and @stlite/browser (a fixed version from cdn.jsdelivr.net) runs the app below. Keeps the text on the phone, sends nothing. A row of keys above the keyboard: 4 spaces, : ( ) " [ ] = . Autocorrect off. An error is shown in full with the line number, in plain words.
Order of work: 1 the pad and its tests (first start in seconds, session_state, bar_chart on Android), 2 kit projects/kharcha-python-app (steps, check_me inside the pad), 3 film. The page stays without a menu entry until the video is out.

**State 1 Jan, 2:20 AM:** website/python-app-pad.html works on Android 14 (Chrome 113): typing, Enter with indent, keys, Run; title, number field, button, metric and bar chart appear about 38 s after the first Run (slow test computer). Small helpers for browsers before Chrome 122 are in the page. noindex, not published, no menu entry.
Open: 1. the ready check fires too early (the grey placeholder also has stElementContainer; wait until the text "Loading Pyodide." and the skeleton are gone), 2. second Run through ctl.writeFile + server.runOnSave: test it, 3. Link and Copy, 4. error with line number, 5. iPhone notes, 6. a test file.
Test way: first send the code with ph.sh, then start film-android.yml with video=phone_live; serve the folder website on the runner and `adb reverse tcp:8000`; Chrome can be asked through adb forward tcp:9222 (see the first lines of the last test in the branch tmp-cmd).

**State 1 Jan, 4:05 AM:** pad finished and tested on Android (Run, quick second run, check, link, chart tools; first start loads 52 MB). Kit: projects/kharcha-python-app, 16 tests. Script and voices done (studio/work_notes/spec_pyphone.py), page make_pyphone.py written, not yet looked at. Film script film_phone_python.py worked up to step 4; next film run started 4:05 AM.

## Finished, 1 January 2027
- Independent review: 7 of 7 checks; 7 must-fix and the should-fix points repaired. English and Bengali: not chosen by the numbers.
- Exception to the kit rule: no ZIP, READ_ME_FIRST or one-click start. The App Pad takes their place, because the student has only a phone.
- App Pad: the app runs in `website/pad/run.html`, a closed frame without our origin, so code from a link cannot read anything of this website. Linked code has its own place. Test with the real Python: `pad-test.yml` (first start 9 to 12 seconds, about 70 MB).
- Before 12 February: publish `website/pad/` (index.html, run.html, check_me.py) after the owner's yes: entry in website/known.json, then site-publish.
- 1 January, 8:36 AM: the owner approved the video in the admin and answered "okay" to the question about pythonforai.in/pad. Open: one run of the new App Pad on the Android system (film-android), then known.json and site-publish.
