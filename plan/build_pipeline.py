"""One master list of every video topic: plan/pipeline.json, read from the strategy text, the idea pool and posting/plan.json.
One-time script of 28 Dec 2026 (three new playlists). Later changes go straight into plan/pipeline.json."""
import json, re, sys
from datetime import date, timedelta
from pathlib import Path
R = Path(__file__).resolve().parents[1]; T = Path(sys.argv[1]).read_text(encoding="utf-8")
PL = {1: ("Data skills", "Advanced Excel"), 2: ("Data skills", "SQL for data analysis"), 3: ("Data skills", "Tableau"), 4: ("Data skills", "Power BI"),
 5: ("Automation", "Python automation"), 6: ("Automation", "Excel automation"), 7: ("Automation", "GitHub automations"), 8: ("Automation", "Streamlit apps"),
 9: ("AI projects", "Machine learning projects"), 10: ("AI projects", "Generative AI projects"), 11: ("AI projects", "Neural networks"), 12: ("AI projects", "Phone camera vision"),
 13: ("AI projects", "AI agents and automation"), 14: ("AI projects", "Final-year and college projects"), 15: ("Security", "Cybersecurity controls"), 16: ("Security", "Python scripts for cyber defence"),
 17: ("AI projects", "Pose, face and gesture"), 18: ("AI projects", "Gen AI automation with Claude"), 19: ("Websites", "AI Website Lab"), 20: ("AI projects", "AI coding tools (free plans)"), 21: ("AI projects", "Offline AI (free, private)"),
 22: ("Work and life", "Digital marketing automation"), 23: ("Work and life", "Business automation"), 24: ("Work and life", "Everyday life automation")}
NEW = {22: [("On-page SEO checker for a whole website", "Checks titles, headings, links and images on every page, and lists the fixes", "pfa_seo_checker"),
  ("Keyword finder: pages stuck on page 2 of Google", "Reads your own Search Console data and sends the easy wins to Telegram", "pfa_keyword_finder"),
  ("Get new pages noticed by Google and Bing", "Sitemap and Search Console for Google, IndexNow for Bing. No promise of indexing", "pfa_index_pages"),
  ("Find real questions and draft answers", "Uses your own searches and comments. You approve every reply. No Quora scraping", "pfa_question_finder"),
  ("Off-page SEO: track backlinks and find lost ones", "Checks a list of sites that link to you, and alerts you when a link goes away", "pfa_backlinks"),
  ("Lead form with instant auto-reply and follow-up reminders", "A form saves each lead, replies at once and reminds you to follow up", "pfa_lead_form"),
  ("Slow page report for your website", "Tests your pages for speed every week and shows what to fix first", "pfa_slow_pages"),
  ("Competitor page change alert", "Watches chosen public pages and tells you what changed. Follows each site's terms", "pfa_competitor_alert"),
  ("Monthly client SEO report as a PDF", "Turns Search Console data into a branded report for each client", "pfa_seo_report"),
  ("Google reviews: draft replies for approval", "AI drafts a reply to each review of your own business, and you approve it", "pfa_review_replies")],
 23: [("Daily sales tracker with a Telegram summary", "Type a sale on your phone, get the day's total at night", "pfa_sales_tracker"),
  ("Customer support desk: tickets, AI drafts, human approval", "Collects questions, drafts answers from your own notes, and a person sends them", "pfa_support_desk"),
  ("GST invoice maker with PDF and email", "Fill a short form, get a numbered invoice as a PDF", "pfa_gst_invoice"),
  ("Payment due reminders", "Finds overdue invoices in a sheet and drafts polite reminders", "pfa_payment_reminders"),
  ("Low stock alert with QR scanning", "Scan an item, stock updates, and an alert comes before it runs out", "pfa_low_stock"),
  ("Mini CRM: from enquiry to sale", "One board that shows every enquiry and its next step", "pfa_mini_crm"),
  ("Appointment booking with reminders", "A booking page that blocks double bookings and reminds both sides", "pfa_booking"),
  ("Staff attendance and leave tracker", "Daily attendance, leave requests and a month-end sheet", "pfa_staff_attendance"),
  ("Quotation maker", "Choose items and discount, send a neat quotation as a PDF", "pfa_quotation"),
  ("One dashboard for the whole business", "Sales, stock, payments and customers on one page", "pfa_business_dashboard")],
 24: [("Bill and recharge reminder", "A Telegram message before each due date", "pfa_bill_reminder"),
  ("Expense tracker from Telegram messages", "Send 'tea 20' or a photo of a bill, see a monthly chart", "pfa_expense_bot"),
  ("Price drop alert", "Tells you when a price falls, on sites and APIs that allow it", "pfa_price_drop"),
  ("Warranty and document expiry reminder", "Never miss an insurance, warranty or licence date", "pfa_expiry_reminder"),
  ("Medicine time reminder", "Repeats until you tap Done. A reminder only, not medical advice", "pfa_medicine_reminder"),
  ("Weekly meal plan and grocery list", "Picks meals from your own list and makes the shopping list", "pfa_meal_plan"),
  ("Clean up duplicate photos", "Finds copies and lets you review before anything is deleted", "pfa_duplicate_photos"),
  ("Birthday wishes, sent after you approve", "Drafts each wish in the morning, you tap Send", "pfa_birthday_wishes"),
  ("Morning briefing: weather, calendar and news", "One short message every morning", "pfa_morning_brief"),
  ("Family task list bot", "A shared list in a Telegram group, with reminders", "pfa_family_tasks")]}
MERGE = {"Website Quality Auditor": "22.1", "Enquiry form to Telegram and a sheet": "22.6", "Website Change Monitor": "22.8", "Excel to PDF invoices automatically": "23.3", "Smart Inventory with QR Scanning": "23.5",
 "Live Business KPI Dashboard": "23.10", "Small business app: billing, stock and customers": "23.10", "Reminder bot on Telegram and WhatsApp": "24.1", "Personal expense tracker with charts": "24.2", "AI Invoice Reader & Expense Manager": "24.2", "Automated Price Comparison Dashboard": "24.3"}
SAME = {"Person detected: photo alert on Telegram": "pfa_person_alert", "Interactive Excel dashboard in 15 minutes (already built)": "pfa_excel_dash", "Phone Distraction Detector": "pfa_phone_distraction",
 "Weather forecast app with a rain alert (Open-Meteo, no key needed)": "pfa_weather_alert", "Excel file that updates itself every morning on GitHub": "pfa_excel_auto", "Run Python every day for free": "pfa_python_daily",
 "Chat with your PDF (RAG), free": "pfa_chat_pdf", "XLOOKUP vs VLOOKUP vs INDEX-MATCH: which one to use": "pfa_xlookup", "50 Excel files into one summary": "pfa_excel_merge", "Automate GitHub with Claude and cron-job.org": "pfa_claude_cronjob",
 "AI found every bug on my website": "pfa_site_bugs", "Free website in one evening: Claude + GitHub Pages": "pfa_free_website", "Update Excel, and your website changes": "pfa_excel_website", "I gave AI my GoDaddy website, safely": "pfa_godaddy_auto",
 "MCP explained: connect AI to Python and Excel": "pfa_mcp", "Rename and sort 1,000 files in seconds": "pfa_sort_files", "Your own AI chatbot in Streamlit": "pfa_ai_chatbot", "Student marks analyser: ranks, toppers, weak subjects": "pfa_student_marks",
 "Run AI on your laptop without internet": "pfa_offline_ai", "AI in Excel: what works free": "pfa_ai_excel", "Antigravity vs Codex vs GitHub Copilot: best free AI coding tool": "pfa_ai_coding_tools", "Power Query: clean 10 messy files in one click": "pfa_power_query",
 "Chat with your notes, fully offline": "pfa_offline_notes", "Deploy any Streamlit app free in 5 minutes": "pfa_streamlit_deploy", "Build your first AI agent: it researches and shows its proof": "pfa_research_agent", "Resume reviewer app": "pfa_resume",
 "Build and test a Python app with OpenAI Codex": "pfa_codex_app", "Send 100 personal emails from an Excel list": "pfa_excel_emails", "A team of AI agents: researcher, analyst, writer": "pfa_multi_agent", "Analyse 1 lakh sales rows with free SQLite": "pfa_sql_start"}
rows = []; add = lambda pl, topic, what="", note="": rows.append(dict(pl=pl, topic=topic.strip(), what=what.strip(), note=note.strip()))
L = [x.strip() for x in T.split("\n")]; a, z = L.index("Playlists and starter videos"), L.index("Project pool additions (from the two idea files)")
pl, skip = None, {"Data skills", "Automation", "AI projects", "Security"}; i = a + 1
while i < z:
    m = re.match(r"(\d+)\. (.+)", L[i])
    if m and int(m[1]) in PL: pl = int(m[1])
    elif pl in (18, 19) and re.fullmatch(r"\d+", L[i]): add(pl, L[i + 1], L[i + 2], "Cost: " + L[i + 3]); i += 3
    elif pl and pl < 18 and L[i] and L[i] not in skip: add(pl, L[i])
    i += 1
D = json.loads((R / "plan/project_pool_additions.json").read_text(encoding="utf-8"))["new_topics"]
KPI = {"Live Business KPI Dashboard": 4, "Portfolio Analytics Studio": 4}
for t in D: add(KPI.get(t["title"]) or int(re.match(r"\d+", t["playlist"])[0]), t["title"], t["what"], t.get("note", ""))
for k, v in NEW.items():
    for t, w, vid in v: add(k, t, w); rows[-1]["id"] = vid
P = json.loads((R / "posting/plan.json").read_text(encoding="utf-8")); longs = P["longs"]
if not any(v["id"] == "pfa_lead_form" for v in longs):
    order = [(22, 6), (22, 1), (23, 1), (24, 2), (22, 2), (23, 3), (24, 3), (22, 3), (23, 2), (24, 9), (22, 9), (23, 7), (24, 1), (22, 4), (23, 5), (24, 7), (22, 5), (23, 4), (24, 4), (22, 7)]
    old = longs[10:]; assert len(old) == 20; mix = []
    for o, (k, n) in zip(old, order): t, _, vid = NEW[k][n - 1]; mix += [o, {"id": vid, "title": t, "playlist": f"{k} {PL[k][1]}", "build_week": ""}]
    for j, v in enumerate(mix): v["build_week"] = str(date(2027, 1, 25) + timedelta(weeks=j // 2))
    P["longs"] = longs = longs[:10] + mix; f = R / "posting/plan.json"; s = f.read_text(encoding="utf-8"); b, e = s.index('"longs": [') + 10, s.index('\n  ],\n  "reels_per_long"')
    f.write_text(s[:b] + "\n" + ",\n".join("    " + json.dumps(v, ensure_ascii=False) for v in longs) + s[e:], encoding="utf-8")
days = []; d = date.fromisoformat(P["launch_date"])
while len(days) < len(longs):
    if d.strftime("%a") in P["long_days"]: days.append(d)
    d += timedelta(1)
when = {v["id"]: (str(x), v) for v, x in zip(longs, days)}; n = {}; ref = {}
for r in rows:
    n[r["pl"]] = n.get(r["pl"], 0) + 1; r["no"] = f"{r['pl']}.{n[r['pl']]}"; r["group"], r["playlist"] = PL[r["pl"]]; r["id"] = r.get("id") or SAME.get(r["topic"], "")
    w = when.get(r["id"]); r["date"] = w[0] if w else ""
    r["status"] = "Merged" if r["topic"] in MERGE else ("Ready to approve" if w[1].get("finished") else "Scheduled") if w else "In the pool"
    if r["topic"] in MERGE: r["note"] = "Now part of " + MERGE[r["topic"]]
have = {r["id"] for r in rows if r["id"]}; assert not set(when) - have, set(when) - have; assert not set(MERGE) - {r["topic"] for r in rows}, set(MERGE) - {r["topic"] for r in rows}
seen = [r["topic"].lower() for r in rows]; assert len(set(seen)) == len(seen), [x for x in set(seen) if seen.count(x) > 1]
led = json.loads((R / "posting/ledger.json").read_text(encoding="utf-8"))
for r in rows:
    if r["id"] in led["approved"]: r["status"] = "Approved"
json.dump(dict(updated="2026-12-28", topics=rows), open(R / "plan/pipeline.json", "w"), ensure_ascii=False, indent=1)
from collections import Counter; print(len(rows), Counter(r["status"] for r in rows), n); print(days[-1])
