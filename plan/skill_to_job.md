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
