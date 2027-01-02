# Skill analyser with real jobs ("Skill to Job"), owner's idea of 31 Dec 2026, 12:47
Study, architecture and road map: a private Claude doc of the owner, "Job Match engine for Python for AI" (link is in his chat).
**State: owner said yes to all five decisions on 31 Dec 2026, 4:28 PM. He creates the public repository himself (name asked: skill-to-job). He wants the section on the site NOW and growing gradually, so the gates no longer hold back the launch; honest numbers on the page instead.**
Tests (studies/job_sources_probe.py, studies/job_fresher_probe.py, workflow study-jobs.yml): 412 board addresses tried, 231 answered, 116 companies with 3,610 India jobs in 21 s; of 2,333 texts read only 71 (3%) suit a fresher. So: learning plan and "one skill away" first, not a job list.
Never: Naukri, LinkedIn, Indeed. Adzuna only with label, no login, no full texts, no statistics from its data. No personal data; matching in the browser. Separate public repository. Not before the channel launch work.
Gates: 1 = 14 good nights, 95% links alive, 300 beginner openings; 2 = 20 invented profiles, 16 sensible; 3 = 10 real students, then his approval. Planned launch 21 Mar 2027.

## Deep search of company websites, added 31 Dec 2026 (owner, 13:00: search company websites, grow gradually, free)
Tests: studies/company_sites_probe.py (Wikidata: 4,119 organisations with a website; careers page on 130 of 400 random ones and 69 of 129 large ones; 35 of the 129 refuse) and studies/big_employers_probe.py (12 large employers report about 24,000 openings; of 293 sampled at 13 employers 15 clearly for beginners, 88 without years; many are old).
Design: finder (60 new sites a night, at most 7 pages, robots.txt first, 2 s pauses), readers per system, cleaner, guard (change over 30% = keep yesterday and warn), Sunday review of 40 doubtful records. Every site ends as live, card with link, or look again in 3 months.
Readers: 1 Greenhouse, Lever, Ashby, SmartRecruiters; 2 SuccessFactors, Oracle, Workday, Zoho Recruit; 3 JobPosting data in pages; 4 Darwinbox, RippleHire (browser, after launch). A refusal is final: no disguise, no proxies. Read each system's terms before launch.
Targets: 31 Jan 200 read + 100 cards; 21 Mar 400 + 300; Dec 2027 700 + 800. Beginner-rich sectors first.

## Live since 31 Dec 2026, about 5:35 PM (owner: "I want the section to be incorporate in the site now and we can grow gradually")
- Repository compukidsdgp-creator/skill-to-job (made by the owner): engine.py, boards.json, skills.json, names.json, official.json, data/. Runs every night 2:40 AM IST (engine.yml). First night: 1,728 openings, 98 companies, 25 clearly for beginners, 91 without years.
- Website: website/skill-to-job.html, website/assets/jobs/ (words.js, app.js). The page reads the newest data straight from the engine's repository, so no upload is needed every night; assets/jobs/openings.json is only the reserve. After a change: python3 tools/jobs/site.py, tests tools/jobs, workflow jobs-page.yml (input live=yes looks at the live page), then site-publish.yml.
- Rules read on 31 Dec 2026 (studies/terms_probe.py): closed for us: SmartRecruiters (robots.txt), EXL, Genpact, Fortis, Kotak, Mahindra, Hero (terms) = cards with a link. Birlasoft: terms not found yet. Read: Greenhouse, Lever, Ashby, Trent, Vodafone Idea, Lupin, Startek, Zensar.
- Next: 1. finder for new company websites (60 a night, robots.txt and terms), 2. Zoho Recruit and JobPosting readers, more companies with beginner jobs, 3. Adzuna when the owner has made the free account (id and key go only into GitHub Secrets of skill-to-job: ADZUNA_ID, ADZUNA_KEY), 4. after 4 Jan check that the Python plan links to learn.html, 5. Sunday look at doubtful records.

## Adzuna, connected 31 Dec 2026, evening
- The owner saved ADZUNA_ID and ADZUNA_KEY as secrets of THIS repository (not skill-to-job). So tools/jobs/adzuna.py runs here (jobs-adzuna.yml, every night 3:50 AM IST, 30 requests) and writes one file to the branch jobs-data, without a history. The page reads it from there and ignores it when it is older than 3 days.
- Only for visitors with no or up to 1 year of experience, in a block of its own, every advert with the label "by Adzuna" and link. Its numbers are never shown and never enter the counts or the skill demand (Adzuna's terms). No real advert goes into the repository or its tests.
- Left out: no employer named, fee or deposit, WhatsApp or Telegram contact, "backdoor", male or female only, older than 30 days.

## Version 2 of the page, 31 Dec 2026, evening (list of improvements sent by the owner, 6:26 PM)
Done: skills with four levels and own words, "Why we ask this", map with score after every skill, missing skills in blue, speed, replay, never empty, report button at the end, job cards with initial, badges, chips and "why shown", one-skill cards, plan as a timeline with ticks, short report on phones, real "last checked", card to share, answers kept in the tab, keyboard.
Changed on purpose: no pretended "14 minutes ago", only the real time. Answers in sessionStorage (shared phones and school computers), only the ticks of the plan stay on the device. Company initials, not logos (outside requests, trademarks). Safety line stays visible beside the openings. Adzuna numbers are never shown.
Lessons and guides: the page reads learn.html and assets/data/blogs.json of the live website, so the button "Start the free animated lesson" comes by itself when the lessons go live on 4 Jan 2027. Check it that day.

## Version 3, owner's four ideas of 31 Dec 2026, 23:45 (**DECIDED: owner said yes to the order below on 31 Dec 2026, 23:48, and wants to be kept informed with updates**)
Measured that night in 1,728 openings: software developer 206 (60 companies), sales 154 (40), devops/cloud 68 (30), accounts 55 (31), data science 52 (24), HR 46 (19), support 33 (21), marketing 32 (20), data engineer 25 (16), business analyst 10 (6), DATA ANALYST ONLY 9 (9), none of them for beginners.
Rule proposed: a role shows percentages only from 30 openings at 10 companies; below that a hand-made list with the words "our list, not measured".
1. Skill gap by role: yes, first. Priority = how often employers ask x how far the visitor is. No invented percent for a person's skill: four levels, later a short check of 5 questions per skill.
2. Freelance matcher: yes, second. Services only where we have a video and a tested kit. No promise of income, scraping left out at the start.
3. Dashboard: yes, without login, kept on the device only when the visitor agrees, with "delete all" and a backup file. Accounts only after a new decision (personal data, visitors under 18).
4. Career path and pay: path yes; pay last, only as range + source + date + number of salaries + link, after reading each source's terms. Never Indeed, Naukri, LinkedIn. PLFS is official but its groups of jobs are broad.
Start not before 5 Jan 2027 (video marathon first).
Build plan: Tue 5 Jan skill gap by role (engine counts per role, page, tests); Thu 7 Jan short skill check, 5 questions per skill, and one lesson, video and project per gap; Sat 9 Jan freelance matcher; Tue 12 Jan dashboard on the device; Fri 15 Jan career paths, pay only from sources whose terms allow it. After each part: checks, live page looked at, a short update to the owner (what is new, what he can try, what comes next). Pages per role after that.

## 2 Jan 2027, midday: finder and two readers are live
- Nights of 1 and 2 Jan: both good, 193 boards answered, 98 companies, 1,702 openings, 24 for beginners. No repair was needed.
- `finder.py` (finder.yml, every night 4:10 AM IST, 60 sites; or one address by hand), list `seeds.json`: 200 companies by hand, those with beginner jobs first, then 3,270 from Wikidata. robots.txt before the first page, at most 7 pages, 2 s pauses, terms page read, refusal final. No answer: once more after a week, then every 90 days.
- First 120 sites: 30 career pages to link, 22 closed doors, 7 terms say no, 3 robots.txt say no, 1 new company for the engine (Digitide, Oracle). eClerx (603 openings) waits: no terms page found, as with Birlasoft; until then a card with a link.
- `readers.py`: JobPosting notes and Zoho Recruit. Tested with invented pages; no real company with them was met yet, so the Zoho reader is NOT proved on a real page. Look at the log line "zoho: another form of page".
- 30 new cards in official.json (hotels, shops, hospitals, customer service, finance), links as the finder opened them.
- Next readers worth building, by what was seen: Phenom (Conduent, IDFC FIRST), PeopleStrong (CARE, RBL), SuccessFactors (HGS, Firstsource).
- Idea for the page (needs site-publish and the owner): in "Large employers" show those of the best sector first, because only 12 are shown.
- After the run of 2 Jan, 1:44 PM: 194 boards, 99 companies, 1,874 openings, 31 for beginners, 115 without years. Digitide: 400 pages read in the first night, 171 different openings; the rest follows in the next four nights.
