# Video marathon (owner, 31 Dec 2026, 19:25: "focus on the videos straight away with our locked standard")
From 31 Dec 7:35 PM to Mon 4 Jan 7 PM (extended by the owner, 31 Dec 19:29; then the quality review). Lessons pause until then: 38 are written.

Order: phone_app, upi_scams, **phone_python (new, owner 31 Dec 11 PM: a Python version with Streamlit and GitHub)**, research_agent, free_website, excel_dash, xlookup, excel_auto (ai_faceoff only when the real answers are here). Then the "build it with me" parts of the business videos.

**Owner, 2 Jan, 12:02 AM: away until Mon 4 Jan evening. Full responsibility here: quality control first, then pace and use of the weekly credit. No questions to him until then; finished videos wait in the admin. A slot does not stop after one video: go on with the next while the work is good. Independent review before every render. Full report Mon 7 PM.**

**Owner, 1 Jan, 11:51 PM: the run through the map has the 3D camera effect of the Person Detection video, in every video (`flow.run`). Rendered again with it: jarvis, research_agent, upi_scams, free_website, excel_dash. Remakes of older videos keep this effect.**

Rules for every slot
1. Pull main. Read this file, `STYLE_GUIDE.md` (version 2, LOCKED) and the notes of the running video (`plan/<video>_remake.md`).
2. One video at a time. Go on from the first open box. Quality before speed: a video that does not pass stays open.
3. Tick a box only when it is really done and pushed. Write what the next slot must know in the notes.
4. While a render or a voice job runs on GitHub, prepare the next video (kit, tests, film script).
5. Render to private Drive only. Do not post, upload or approve.

| Video | Kit + tests | Real film | Script checked | Voice | Render + reels | Guide + thumbnail | Seven checks (independent) |
|---|---|---|---|---|---|---|---|
| phone_app | yes | yes, one take | yes | yes | yes, 31 Dec 10 PM, private Drive | yes | 7 of 7, repairs made. Waits for the owner |
| upi_scams | yes, 20 tests | yes, one take | yes | yes, voice check fine | yes, 1 Jan 2 AM, private Drive, reels cut | yes | 7 of 7, 4 must-fix and 7 should-fix points repaired. Waits for the owner |
| **complete flow (check 8)** | owner yes 1 Jan, 1:02 PM | research_agent, upi_scams, jarvis | studio/flow.py | yes | rendered 1 Jan afternoon | | all three wait for the owner. Every next video needs it, also the remakes of the business videos |
| phone_python (new) | yes, 16 tests, App Pad with its own test | yes, one take, Android 14 | yes | yes, voice check fine | yes, 1 Jan 5:30 AM, private Drive, reels cut | yes | 7 of 7, 7 must-fix points repaired. Waits for the owner. App Pad must go online before 12 Feb |
| research_agent | yes, 20 tests, three questions with the real model | yes, one take, Windows, real Ollama and browser | yes | yes | yes, 1 Jan 10 AM, private Drive, reels cut | yes | 7 of 7, 6 must-fix and the should-fix points repaired. English and Bengali tracks in the private Drive. Waits for the owner |
| free_website | kit + 40 tests | yes, one take, Windows; Android 14 emulator pictures | yes | yes | 1 Jan evening, private Drive | yes | independent reviewer: 5 must-fix and 6 should-fix points, repaired the same evening |
| excel_dash | kit + 34 tests | yes, take 5, Windows, LibreOffice | yes | yes, voice check fine | render started 2 Jan 12:00 AM, private Drive, reels follow by themselves | yes | independent reviewer: 5 must-fix and the should-fix points repaired. 7 steps and 30 lines (standard says 4 to 6 and 10 to 25): tell the owner on Monday |
| xlookup | `projects/lookup-doctor/build_it`, 44 tests | take 2 (2 Jan, 1:10 AM), LibreOffice + VS Code, Windows | yes | yes, voice check fine | 2 Jan, about 2 AM, private Drive | yes | independent reviewer: 5 must-fix and 10 should-fix points, repaired. English and Bengali tracks. Waits for the owner |
| excel_auto | `projects/morning-excel-report/build_it`, 49 tests | take 4 (2 Jan, 4:40 AM), Windows, real Task Scheduler | yes | yes, voice check fine | 2 Jan, 6 AM, private Drive, reels cut | yes | independent reviewer: 5 must-fix and 8 should-fix points, repaired, film taken again. English and Bengali tracks. Waits for the owner |
| phone_distraction | `projects/phone-distraction/build_it`, 23 tests | take 1 (2 Jan, 6 AM), Windows; a sample video in the place of the webcam, the video says so | yes | yes, voice check fine | 2 Jan, 7:45 AM, private Drive | yes | independent reviewer: 5 must-fix and 10 should-fix points, repaired. English and Bengali tracks. Waits for the owner |
| weather_alert | `projects/rain-alert/build_it`, 23 tests and the real service | take 5 (2 Jan, 8:36 AM), Windows, real forecast, Jakarta; real GitHub runs (`rain-kit.yml`) | yes | yes, voice check fine | 2 Jan, 10 AM, private Drive | yes | independent reviewer: 6 must-fix and 10 should-fix points, repaired, film taken again. English and Bengali tracks. Playlist moved from 8 Streamlit to 24 Everyday life automation. Waits for the owner |
| person_alert | `projects/person-alert/build_it`, 27 tests | take 1 (2 Jan, 10:58 AM), Windows: a real flood of 78 messages, and a real first photo with only a foot | yes | yes, voice check fine | 2 Jan, private Drive | yes | independent reviewer: 5 must-fix and 8 should-fix points, repaired. English and Bengali tracks. Thumbnail changed after the cold viewer test ("Who is" promised too much). IP Webcam not tried on a real phone: the practice camera plays it. Waits for the owner |
| claude_cronjob | `projects/night-shift/build_it`, 29 tests | take 4 (2 Jan, 4:20 PM), Windows: a real traceback, and GitHub awake 5 seconds after our bell | yes | yes, voice check fine | 2 Jan, private Drive | yes | independent reviewer: 5 must-fix and 10 should-fix points, repaired. English and Bengali tracks. Old film replaced. cron-job.org not run by us (needs an account): said so in the video and in READ_ME_FIRST. Waits for the owner |

Usage (owner's picture, 1 Jan 9:03 AM): week 16% used on day 2, reset Wed 6 Jan 9:30 PM; double usage ends 3 Jan. Aim: at most about 80% by Mon 4 Jan 7 PM. Keep tool output short; heavy work (film, script, review) before 3 Jan ends.

How the phone video was made (use it again): film script `studio/record/film_<video>.py` (Android: `film-android.yml`, Windows: `film-windows.yml`), test it live with `film_phone_live.py`; template `studio/make_<video>.py` with film left, explanation right; line lengths come from the voice files; two pictures per spoken line are looked at before the review; then an independent reviewer rebuilds the lesson; then `render.yml`.
Type slowly in tests, like a student: only then the autocompletion fault of Acode was seen.

Admin (owner, 31 Dec 23:34: only the newest versions): `"update": true` in posting/plan.json hides an old version from his approval list ("New version coming"). **When the new version is rendered, take the word away in the same commit.** Ten days before its date an old version comes back by itself.
After the order above: phone_distraction, weather_alert, person_alert, claude_cronjob, jarvis_control (goes on with the student's my_jarvis.py), then ai_faceoff when the answers are here.

Faster from now on (1 Jan): `studio/record/win.py` (tools for every Windows film: edit_to() types only what differs from the next step file), `studio/film_page.py` (shared page parts, see make_upi.py), `studio/work_notes/*_upi.py` (spec, guide, reels as patterns). Two pictures per line: /tmp/pv2.sh with VID= and MK=.
Start the teacher's voice (myvoice.yml) first: it needs about 40 minutes.

**App Pad, 1 Jan evening:** Enter after a colon was broken on Android (found by the real run), repaired; the whole lesson then ran through on Android 14 and in pad-test. Published 1 Jan, 10:35 PM after the owner's yes (pythonforai.in/pad, not in the menu).

**App Pad is online since 1 Jan, 10:35 PM** (owner's yes, 10:28 PM): pythonforai.in/pad.

**Open at 2 Jan, 7 PM:** claude_cronjob is complete (render, reels, tracks, admin). Next: jarvis_control (goes on with my_jarvis.py, the outro of claude_cronjob promises it), business remakes. Wishes for the owner: try person_alert once with an old Android phone; try the cron-job.org steps once with a free account.
**Credit (owner, 2 Jan, 5:56 AM): 24%.** Pace: about 55% by Sunday night, 75 to 80% by Monday 7 PM, 95% by Wednesday 9:30 PM. More than one video in a slot.
**Thumbnails:** with his picture in all finished videos (`studio/owner_thumbs.py`). Every new video: one line there, and the cold viewer test (plan/thumbnails.md).
