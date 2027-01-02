# Python for AI: locked video standard

Locked by the owner on 25 Dec 2026 ("lock it"). The reference video is `pfa_person_alert` (Person Detection Alert on Telegram, 7 min 49 s).
Every new long video copies its structure, look, motion and sound. A change to this standard needs the owner's OK.

**Since 31 Dec 2026 read "Video standard, version 2 (LOCKED)" first. It wins over the structure below.**

## 1. Structure (in this order)

| # | Part | Length | What it does |
|---|---|---|---|
| 1 | **3D cold open** | ~12 s | One moving 3D camera shot of the finished project working end to end (4 numbered shots), then a pull-back to all parts together with 3 chips naming what we use. The hook line is voiced over it. Never a logo first. |
| 2 | **3D brand intro** | about 2 s (`hold` 1.8) in new and remade videos, owner 30 Dec 2026; 4.2 s in the 12 videos approved before | Light streaks → extruded logo swings in with light sweep → 8 tool tiles orbit → "Python for AI" letters rise → tagline → push-in and flash. Music + sound design only. |
| 3 | The plan | ~20 s | "₹0 / all tools free", code on GitHub, the numbered parts as cards. |
| 4 | How it works | ~25 s | One flow diagram of the whole system, drawn step by step. |
| 5 | Setup + parts | most of the video | One scene per step, progress pills top right (current part yellow, done parts outlined). Code typed in an editor scene, explained with side cards that appear on the spoken word. |
| 6 | The common mistake | ~25 s | Show the failure, then the fix. |
| 7 | Use it responsibly | when the topic touches people, privacy or security | ✓ / ✗ cards. Defence-only for security topics. |
| 8 | **Cinematic run-through** | ~30 s | Widescreen bars, 3D world, camera glides node to node, glowing data packet, numbered stage captions (01–05), film grain, vignette, sound on each move. |
| 9 | GitHub + Secrets | ~60 s | `.gitignore`, git commands, repo page, clone-and-run, GitHub Secrets, workflow file, tests pass, Telegram "new version is live". |
| 10 | Challenge | ~15 s | Two feature ideas; "post your GitHub link in the comments". No promises about featuring viewers. |
| 11 | Outro | ~15 s | Teacher's tip in the owner's cloned voice (no name spoken), soft "coming up" line, subscribe. |

## 2. Hook and script

- First spoken line: at most 14 words, true, shows the result, no clickbait.
- Hinglish narration written in Devanagari (English terms spelled the way they sound: गिटहब, स्ट्रीमलिट). Everything on screen, all code and titles: English.
- No exam years, no invented statistics, no "most people", no firm promises about future videos.
- Claims about tools are checked against the real tool (model names, ports, menu names, sizes).
- Every script and project is reviewed by an independent checker before voicing.

## 3. Look

- Background `#13213a` with soft blue radial glows and a fine dot grid. Panels `#192c4b`, outline `#2c4570`.
- Accent yellow `#ffd43b` (chapter kickers, numbers, active pill), Python blue `#3776ab`, alert red `#ef4444`, success green `#58c17c`, cyan `#22d3ff` (logo).
- Fonts: Inter / Inter Display (headings 800–900), JetBrains Mono for all code, ligatures off.
- Brand header top left on every scene: logo `assets/brand/logo_v2.png` + "Python for AI". The logo is one file: replacing it re-brands every video on re-render.
- The "AI" in the video header, intro wordmark and thumbnail is yellow `#ffd43b` (owner's decision, 25 Dec 2026). The logo files keep their cyan.
- Illustrations are our own (generic room, phones, routers). No real people, no copied app interfaces or third-party logos except the unaltered tool icons in the intro.

## 4. Motion

- Step effects (fade, pop, grow-typing, draw, mark, pulse) timed to the spoken word with `data-w`. Something must change on screen at least every 6 s.
- 3D scenes use `data-live` functions driven by the frame clock: camera = translateZ(dist) rotateX(pitch) rotateY(yaw) translate3d(target). Ease in-out between keyframes, slight sway, blur on fast moves, depth-of-field blur on far objects.
- Numbered captions bottom left in 3D sequences.

## 5. Sound

- Narrator: Rohit (Indic Parler). Owner's cloned voice only for the closing teacher's tip.
- Music bed under the whole video; synthesized SFX (`render.py` `_sfx`): riser, whoosh, swish, impact, ding. Ding when a notification lands; whoosh/swish on each 3D camera move.
- YouTube "altered or synthetic content" label always on.

## 6. The project behind the video

- A working project in its own public repo: code, `README.md`, `requirements.txt`, `.gitignore` (secrets file excluded), `secrets.toml.example`, `tests/` (pytest), `.github/workflows/check.yml` (test on push + Telegram message using GitHub Secrets), licence file.
- Tested before the video is made. Errors never print tokens. Free tools and free API tiers only.
- Exception (owner's OK, 25 Dec 2026): playlist 18, Gen AI automation with Claude, may use a paid Claude plan or API key. Every such video carries the paid-tool disclaimer on screen and in the voiceover within the first minute, at the top of the description and in the README. The exact wording is in the strategy doc under playlist 18.
- Same exception for playlist 19, AI Website Lab (owner's OK, 26 Dec 2026): videos 2, 3, 6, 9 and 17 use a paid Claude plan and carry the same disclaimer; videos 15 and 16 also say that the AI API has free limits or costs money. GitHub Pages is never shown for an online shop, real customer or sales data is never shown, and logins stay in GitHub Secrets. The full list is in the strategy doc under playlist 19.
- If the project cannot honestly run on Streamlit Cloud, the video does not show a cloud deploy.

## 7. Thumbnail and SEO

- Thumbnail 1280×720: logo + name top left, 2–3 big words, the result on a phone, one pill with the stack, "FREE CODE" stamp.
- Title ≤ 70 characters, keyword first, "(Hindi)" at the end. Description lead = what you build + the steps. Chapters from scene labels.

## 8. How to build one (commands)

1. Write and test the project in its own folder.
2. Spec `specs/<id>.json` (scenes, say lines, sfx, seo) → independent check.
3. Voice: until the new repo has its own voice workflows, the CBSEMock voice workflows run on a temporary branch; clips are copied into `voice/<id>/`.
4. Scenes: `make_tpl.py` (+ `scenes_v2.py` for the cold open, intro, cinematic and GitHub scenes) → `templates/<id>.html`.
5. Preview stills: `python3 render.py <id> --preview t1,t2,...` and look at every scene.
6. Render: `python3 render.py <id> --out <file>.mp4` (about 8 min of rendering for an 8-minute video).
7. Owner reviews → approve or ask for changes.

## Reels (3 per long video): the owner's structure, 27 Dec 2026
| Time | Part | Lines in `say` |
|---|---|---|
| 0-3 s | Hook: finished result, shocking failure or bold claim. Never setup | 1 (about 38 letters) |
| to 12 s | Problem | 2-3 |
| to 28 s | Quick win: one idea only | 4-6 |
| then | Cliffhanger, then the call to action: full video and free code | 7-8 |
| last 2-3 s | End card | made by the builder |
- Reel 1 = hook (the result), reel 2 = value (one technique, formula or snippet), reel 3 = teaser (strongest cliffhanger).
- 25-45 s, a new shot at least every 2.5 s, no silence. `studio/cut_reels.py` refuses a reel that breaks any of this.
- New short Hinglish voice lines for every reel, never reused long-video lines. Large English text for every line in `screen`. No invented numbers.
- Never say "link in description" in the voice: links there do not open from Shorts or Instagram. Say the full video is on the YouTube channel.
- Order: write `studio/reels/<id>.json`, run voice, save clips, run "Voice: compare recordings", look at `--stills`, then `reels.yml`.
- `render.yml` starts the reels after the long video. The owner approves both in the admin. A new cut or render needs a new approval.
- For playlists 18 and 19, set `seo.cost` in the spec (`free`, `paid`, `paid_or_api`, `api_limits`). Without it nothing is posted.
- The written guide in `blog/posts/` must exist before the video can be posted, because the description links to it.

## SEO (checked in the admin's SEO tab)
- Every spec needs `seo`: `keyword` (what people type), `title` (all search words, up to 70 letters, ends with "(Hindi)"), `lead` (first line holds all search words), `tags`, and `hi` with a Hindi `title` and `lead`.
- Run `python3 tools/seo/seo.py score` before a video is offered for approval. It must reach 90.
- A new title for a public video goes into `seo/changes.json` as `{id, video, old, new, why}`. Only the owner's Approve button makes it live.
- Reply drafts use only the video's written guide, so the guide must answer the usual questions: cost, what is needed, does it work on a phone, common errors.

## Safe for ads and trademarks (28 Dec 2026)
- **Cricket:** say "T20 cricket". Never use a league or team name, logo, jersey colours, player photo, match clip or commentary, in the video, thumbnail, title, tags or repo name. BCCI treats a monetised video as commercial use. On screen use invented teams; real past matches only as plain data from an open source, with credit.
- **Predictions:** test the model on matches that are already over. Never predict an upcoming match, give tips or odds, or name or link a betting or fantasy app. India's online gaming law (in force since 1 May 2026) punishes advertising money games. Say on screen and in the voice: "For learning only. Not for betting."
- **Money:** no buying advice on gold or shares, no promised returns.
- **Scam videos:** show how to spot and stop a scam, never how to run one. Generic screens and our own voice only.
- **Jarvis videos:** the name is only the project's nickname. Our own circle design and voice, never the film character, suit, clips, music or a copied voice.
- **AI face-offs:** show real answers only, same prompt, same day, date on screen.
- **Games:** our own art, names and sounds. Made for a general audience, not for children.
- `tools/posting/texts.py` stops a title, description or tag that has a risky word.

## "Learn with ease" lessons (LOCKED, approved by the owner on 27 Dec 2026)

Owner-approved change, 28 Dec 2026: when a program stops with an error, the player says "Python stops here."

The approved sample is `learn/lessons/for-loops` built with `learn/template.html`. Every lesson keeps this design. Do not change it unless the owner asks.

- **Order:** opening screen with a small live animation, then Explain, Watch, Programs, Run, Assignment.
- **Content:** 5 programs for a small topic, 6 for a normal one, 8 for a big one (approved 27 Dec 2026; the number for each lesson is `size` in `learn/curriculum.json`), and the same number of challenges, each like one program. Levels rise from 1 to 4 (Easy, Medium, Hard, Challenge). A project lesson builds one project in 5 to 8 stages. Simple English, with a Hindi switch for every explanation; code stays in English.
- **Only the "Watch" animation changes with the topic.** It must show how the idea works, with values the student can change.
- **Colours:** navy page, blue buttons, green success, red errors. Yellow is for what Python is doing now, the stars, and "AI" in the brand.
- **Points:** solved 10 XP, first Check +5, without the hint +5, all 8 +50. Reset always lets a student win the missing stars.
- **Score card** is called a "Self-practice score card", never a certificate.
- **Not used:** accounts or logins, fade-in on scroll, pop-up tours, endless animation.
- **Own examples:** no program or challenge may repeat one from another lesson (`learn/test_all.py` checks). Use everyday Indian examples. Use only what earlier lessons in the plan have taught.
- **Plan:** `learn/curriculum.json` (286 lessons, dates, animation for each). 20 lessons open on 4 Jan 2027 (owner, 27 Dec 2026: lessons start in January, videos on 2 February), then Monday, Wednesday and Saturday; 5 a week from May if results are good (`pace`: 5). Keep 4 weeks ready.
- **Animations:** `learn/watch/`. `stage` with `look: type` (typing screen) or `box` (labelled boxes), `ring` (loops), and `road` (a question splits the road: comparisons, and / or / not, truthy values, if), and `scene` with `look: strip` (cells: letters, list items, bits), `tags` (names tied to values, for is, copies, references) or `pipe` (an expression that gets shorter, with the ranks). Look at `lessons/variables` for how to write the steps.
- **Release:** the owner approves in the admin, Lessons. `learn/release.py` publishes only approved lessons whose date has come.
- Every lesson must pass `PYODIDE_DIR=... python3 learn/test_all.py <lesson>` before it is shown. Nothing goes on the website without the owner's approval.

## Video standard, version 2 (LOCKED by the owner, 31 Dec 2026, 12:29: "LOCK THIS STANDARD.")

The reference video is the new `pfa_jarvis` (31 Dec 2026, 9.8 min, 24 lines, six steps). It holds for every new and every remade long video. **Where an older section of this file says something else (structure, length, drawn scenes), this section wins.** Everything else stays locked as before: voice, brand, "AI" in yellow, sound, SEO, ads and trademarks, reels, practical protocol, quality gate.

1. **Real screen film**, moving, with the real sound (`film-windows.yml`, `studio/film.py`): at least 60% of the video. Drawings only for the opening and for an idea that no screen can show.
2. **Build it with me.** The student starts with an empty file and types 10 to 25 lines himself, in 4 to 6 steps. After every step the program runs, and something new works. Hard parts are ready files that he only imports, and we say so.
3. **Break it, then repair it.** One step fails for real, the student reads the output, finds the reason and repairs it.
4. **Time to type, and help.** Finished lines stay on the screen with "Pause and type". The usual errors stand on one screen, each with its repair. The first line of code is typed before 1:30, better before 1:20.
5. **Something visible happens** because of the student's own code.
6. **Proof at the end.** The student tests his own work (a check file like `check_me.py`), and one part is left as his challenge. The file of every step is in the project (`steps/`), with a one-click start, a check that names problem and repair, `READ_ME_FIRST.txt`, and the small ZIP.
7. **The teacher speaks** (his cloned voice) at the moments of explanation: why this step, what the mistake teaches, the closing thought.
8. **Not one template.** Another opening, order, look and ending than the last three videos. The ending names the next video of the path. One true moment that viewers will tell others about, filmed for real, or none.
9. **Honest.** Waiting time is shown with the real seconds. No claim without saved proof.
10. **Every change of the code is spoken or written on the screen,** also what is deleted, which folder, which file, which command.
11. **Length: up to 10 minutes** for a build-with-me video with pauses (approved with this standard; before: 5 to 8).

    Raw films never go into the public repository: the film workflows save them as `film_<video id>.mp4` in the private Drive, render.yml and reels.yml fetch them, `tools/drive/getfilm.sh <video id>` brings one into the workspace.
12. **The complete flow (check number 8, owner's yes on 1 Jan 2027, 13:02).** The student must see how everything works together, not only single steps. Made with `studio/flow.py`:
    - **The map:** the whole system, drawn part by part while it is spoken, 15 to 25 seconds, right after the first step has worked (within 2:30).
    - **We are here:** a small map at the start of at least three steps lights up the parts that are being built.
    - **The run:** in the second half one real run travels through the whole map, with the camera, and with the real data of the film. 20 to 30 seconds. **In 3D, the camera effect of the Person Detection video** (owner, 1 Jan 2027, 11:51 PM: "i need the same effect with latest 8 checks"): the camera glides from part to part behind a glowing packet, black bars, numbered line below. `flow.run` does it for every video; a small film in the corner stays above the numbered line.
    - Every part and every arrow is true: who really sends what to whom. Free of this rule: phone_app and phone_python (small systems, approved before).
    - Length: this may bring a video a little over 10 minutes, at most 10:30.

**The eight checks, all must be met in the video itself, counted by a reviewer who has not built it:** demo in the first minute; does visible things; the viewer writes the code; setup step by step; help with errors; no paid key needed; proof at the end; **the complete flow** (map, "we are here", one real run). The reviewer also rebuilds the lesson only from what is said and shown. If the topic makes one check impossible (for example a tool that needs a key), that is written down and told to the owner before the build.

**Locked is not frozen, but a change needs both:** a measurement, a student or a comparison that shows it is better, and the owner's yes.

**Order of the remakes, before new videos:** phone_app, upi_scams, research_agent, ai_faceoff (skip while the real answers are missing), free_website, excel_dash, xlookup, excel_auto. Then "build it with me" parts for the business videos. Then `posting/plan.json`; suggest to the owner to move agent, n8n and MCP into the first six weeks.
**Video slots and build reminders that say "the next unfinished video in posting/plan.json" follow this order first.** Every remake waits for the owner's approval in the admin.

**Not done yet:** 3 to 5 beginners try Jarvis on their own laptops before 2 Feb 2027 (`plan/compare/jarvis_students.md`). The owner approved the video `pfa_jarvis` with its reels in the admin on 31 Dec 2026, 12:41. What the students find is repaired in the kit first; a new render needs his approval again.

## Practical protocol (LOCKED by the owner, 30 Dec 2026)

"We are teaching professional applications." Every new or remade video must engage through its practical use, and students must learn the workflow and why each step matters. No change to this section without the owner's OK.

**Before writing (the plan):** write the block `practical` in the spec: the real problem and who has it, what the student can do afterwards, the workflow with a reason for every step, the setup commands, the limits, and what a viewer changes for his own use or client. If the problem or the use is weak, choose another example first.

**In the video:**
1. The real program is seen working within the first 45 seconds. Recorded screens (`studio/record/`), not drawn pages. Drawn worlds only for the cold open, short explanations and the run-through.
2. The workflow is shown as numbered steps in order. For every step: what happens, why it is needed, and what goes wrong without it.
3. The whole setup is on the screen, every command, in the order in which a beginner types it.
4. One real mistake, its effect, and the repair.
5. The limits are said honestly: what a real business still needs. Nothing is shown early that is taken back later.
6. "Make it your own": what to change, how to test it, and for freelancer videos how to demo it and hand it over. No income promises.
7. Difficult words are explained in the sentence where they first appear. More than half of the time is doing, not talking about it.

**Checks (all three, for every video):**
- A. The automatic check passes: `tools/practical/check.py`. A test refuses a finished video without it.
- B. A reviewer who has not seen the build reads only the script and pictures as a student, and must be able to answer: Which problem is solved, and for whom? What are the steps, in order? Why this order? Can I install and run it with only this video? What can go wrong? What would I change for my own shop, office or client? What is still missing for real use? Each question without a clear answer sends the script back.
- C. The setup is followed from an empty folder on a fresh computer (GitHub), with exactly the commands of the video.

**Keeping the viewer (locked by the owner, 30 Dec 2026).** The goal: at the end the viewer feels, "I have learnt a practical way to build something interesting, and it was worth my time."
- **Result first.** The hook shows the finished result, and the real program runs right after it. Theory comes after the first proof. The title, the thumbnail and the first 30 seconds promise the same thing.
- **A small win at least every 100 seconds:** it runs, the first own enquiry is sorted, a mistake is repaired, it carries my own name. Each win is seen, not only said.
- **One open question** early in the video, answered later. Never a false one, and never something that the video does not answer.
- **One running story** with the same person or shop, not a list of topics. Cut everything that does not move it forward.
- **Easy to find the place again:** step pills, chapters and one clear heading for each step, because learners pause, go back and skip in tutorials.
- **5 to 8 minutes, a build-with-me video up to 10** (owner, 31 Dec 2026). Longer topics become a series.
- **The end gives satisfaction:** a recap "you have now built ..., you can now ...", one challenge that takes 15 minutes, and what it can be used for. Then the subscribe line, once.
- Sources read on 30 Dec 2026: YouTube Help on key moments (the first 30 seconds; bring strong moments forward), Guo, Kim and Rubin 2014 (6.9 million sessions: at most 6 minutes of attention in the middle case, tutorials are paused and revisited), and the order of well-known tutorials (Tech With Tim: overview, demo at 0:35, setup at 1:38). We copy no video, only the order. Our own watch time after 2 Feb decides over all of this.

**After every four videos:** compare them with this list, look at the viewers' comments and the watch time when they exist, and write what must improve into `plan/practical_rework.md`.

Drawn screens and simulations are allowed only where a real recording is impossible (for example a paid account), and then the video says so.

## Quality gate for sprint builds (owner, 28 Dec 2026: "we must not compromise on quality")

Quality comes before the number of videos or lessons. One build at a time. Never shorten or skip a check to reach the next slot. If a slot comes while a build is unfinished, finish that build first and let the queue move.

**A video is marked finished only when all of these are true:**
- The project was really run and its tests pass. Every number and screen in the video comes from that run.
- Facts, prices, rules and free-plan limits were checked on the build day against the official source.
- The independent checker found no open problem, and the SEO score is 90 or more.
- Every voice line was checked against the script. Lines that sound wrong were recorded again.
- Stills of every scene, the thumbnail and the reels were looked at: nothing cut off, no overlap, readable on a phone, "AI" in yellow.
- The practical protocol below is met: `python3 tools/practical/check.py <video id>` passes, and the reviewer could answer all seven questions.
- It does not repeat the hook, the example or the scene order of the last three videos. Each one needs its own idea and its own camera moves.
- Must-include notes, disclaimers and "Safe for ads" rules are met. No class advertising in the description.

**A lesson is ready only when:** learn/test_all.py passes, every error text matches real Python, the Hindi reads naturally, the examples are its own, and the pictures were looked at.

If something does not pass, leave it unfinished, say so plainly to the owner, and do not count it as done.

## Rotating cards (owner, 28 Dec 2026: "I absolutely liked these")
The tutorials page and the Learn with ease page use one shared drum: `blog/drum.css` and `blog/drum.js`. Front card lit, list on the left follows, turns by itself until touched, pause button, still for reduced motion. Locked in `learn/locked.json`: change only after the owner approves.

## Languages: chosen by region (owner, 28 Dec 2026: "not all 3 languages in all videos")

Hindi is on every video. English is added only where the USA and Canada search the topic a lot, Bengali only where Bangladesh does. The owner adds our own voices by hand in YouTube Studio; YouTube's automatic dubbing is not used.

- **Who decides:** `tools/seo/languages.py`, from fixed rules and measured numbers. English: interest in the USA at least 1.1 times India's and 20,000 views on a typical video, or about the same interest and 50,000 views. Bengali: 20,000 views on the Bangla search, or 10,000 and more interest than India. After launch, 15% real viewers from the region (300 views or more) also decide. The owner's own choice in the admin always wins.
- **Numbers:** measured by `languages.yml` every day, only what is missing or older than 90 days. Never guess one.
- **Every new video in `posting/plan.json` also needs a line in `plan/languages.json`** (topic, and `no` with a reason when a language makes no sense: India-only topic, Hindi speech in the picture).
- **Tracker:** admin, Languages. Steps: script, voice, file ready, added by the owner. Only the owner presses "I added it".
- **To make now:** `python3 tools/seo/languages.py`. Make the voices of a video after its Hindi version is finished and before its date. If time is short, the voice waits and the Hindi video goes out.
- When a video will get English or Bengali, build it with English on the screen, and no rupee sign where it can be avoided. That is decided before the scenes are made.

**English:** `studio/english/<id>.json`, natural American English (rewrite, do not translate; dollars or no currency, no Indian-only references), one line for each Hindi line. `python3 tools/language_voice.py <id> en` records and times it. Voice: Kokoro `am_michael`, a computer voice. Say so when asked. Write names the way they are said ("dot P Y").

**Bengali:** `studio/bengali/<id>.json`, for Bangladesh: standard Bangladeshi words (পানি, লিংক), আপনি, tech words as people say them. Examples with টাকা, bKash, SSC and HSC; no GST, UPI or CBSE. No income promises. Voice: Indic Parler "Arjun" (male): `voice.yml` with `inputs[language]=bn`, then `voice-fetch.yml`, then `python3 tools/language_voice.py <id> bn`. Titles (`seo.bn`) lead with AI and the useful result, in Bengali script plus "Bangla" and "AI".

**Both:** run `language-check.yml` (`inputs[language]`, `inputs[videos]`); every difference must be spelling only. Bengali uses a listener trained on Bangladeshi speech; it often drops the first letters of a line, which is not a mistake of the voice. Bangla search numbers count only videos in Bangla (at least 5), and the search words must not have a second meaning ("rag", "mcp"). Look at stills beside the words. Then commit, and run `language-track.yml` (`inputs[video]`, `inputs[language]`): it puts the file in the private Drive folder and the admin shows "Get the voice file". One video, more audio tracks: never a second upload.

- Titles, descriptions and subtitles in these languages go up by themselves (`seo.hi`, `seo.bn`, complete scripts). The voice cannot: YouTube has no API for it (checked 28 Dec 2026). Never use a robot in YouTube Studio.
- Early May 2027: compare watch time by audio language. 15% or more: grow. 5 to 15%: improve. Under 5%: stop new tracks. No fourth language before that.

## New lines are marked (2 Jan 2027, from the review of the phone distraction video)
The code that stands still while the viewer types shows in green every line that is new or changed since the step before (`listing()` in `studio/make_phone_distraction.py`, class `nw`). Every new video uses it. Imports at the top and a changed `else` are also named in a note, because a beginner does not see them.
