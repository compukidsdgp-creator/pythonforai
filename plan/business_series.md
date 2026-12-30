# Business automation for freelancers (playlist 37)

Owner's request of 29 Dec 2026, from his PDF "Small Business Automation & Freelancing Masterclass" (12 modules, 60 tutorials, one capstone).
Owner, 29 Dec: well before June. It runs from 12 February to 14 May 2027. 17 videos: 16 parts and the final end-to-end video. Order = `series` in posting/plan.json. Videos that belong to another playlist too have `also`.

## One shop for all parts
Made-up clothing shop, made-up people, no real phone numbers. All parts share one SQLite file and one module, `projects/shop-base` (schema, sample data, tests).
The first part that is BUILT (lead form) creates it; later parts only add tables. Tables: customers, enquiries, activities, quotations, quotation_items, orders, order_items, products, stock_moves, invoices, payments, deliveries, tickets, messages (draft, approved, sent), consents, users, job_log.
Built in part 2 (mini CRM, projects/mini-crm): `deals`, `moves`, `same_person` (two cards of one person are only linked, never merged: use `crm.cards()` to read all cards) and `not_same`. All parts can open one file with SHOP_DB. The AI only points at notes, it does not write them.
Built in part 3 (WhatsApp desk, projects/whatsapp-desk): `chats` (mode bot, person or stop) and `chat_lines` (every WhatsApp message in and out). A chat that needs a person becomes a line in `enquiries` with source whatsapp. The AI only picks the number of an answer in answers.md; words of trouble (`TROUBLE`) go to a person first. The support desk (part 4) should read `chats` with mode person, and respect mode stop.
Built in part 4 (support desk, projects/support-desk): `tickets` (channel email or whatsapp, kind, due, urgent), `ticket_lines`, `drafts` (text, used paragraphs, warnings). The shop's own rules stand in `documents/*.md`, in English, a condition starts with "If". `support.compare()` finds numbers, promises and a missing "if": use it again for every text that an AI writes (quotation, invoice mail, reminder). Sent mails also stand in `messages`. In our test the AI dropped the "if" of the money-back rule two times.
Built in part 5 (quotation desk, projects/quotation-desk): `quotations`, `quotation_items`, `orders`, `order_items`, `order_steps`; prices in `prices.csv` (product, from, price), extra-cost words, sizes and colours in `client.toml`. The invoice (part 6) should read `orders` and `order_items` and never calculate the price again; stock (part 7) should count `order_items`; delivery (part 9) uses `order_steps`. `quote.money()`, `quote.paise()`, `pdf.clean()` and the fonts (Hindi, Bengali) can be used again. Lessons: give the AI one field for each thing (a size inside "detail" got lost, and totals were counted twice); count every number of the AI against the message; the same message can give another answer on another computer.
Rules: money in paise as whole numbers; every status change has a time; an order cannot be handled twice (unique key); nothing is sent before a person approves; Python calculates, AI only sorts and writes drafts; each part also runs alone.

## The final video (pfa_business_os, 25 to 35 minutes)
Joins the real modules of all parts in one Streamlit app with login. One enquiry travels through: AI sorting > customer card > quotation > order > stock > invoice > payment > delivery > repeat message > owner dashboard. An automatic test runs the full flow, and one failure is shown and repaired.
A part that changed since its own video is said on screen. WhatsApp needs a Meta business account: without one the app shows the message as a draft.

## From the PDF: where each module went
1 Leads > 1 | 2 CRM > 2 | 3 WhatsApp > 3 | 4 Support > 4 | 5 Sales > 5, 6, 10 | 6 Stock > 7 | 7 Payments > 6, 8 | 8 Delivery > 9 | 9 Marketing > 11 | 10 n8n > 12, 13 | 11 Dashboard > 14, 10 | 12 Freelancing > 15, 16 | 13 Capstone > 17
Left out: assigning leads to sales staff (small shops have none), live courier APIs (need a business account; explained only), birthday messages and cart recovery (small variations of part 11), demand forecast (needs long real history; video pfa_cash_flow teaches forecasting), expense dashboard (part of 14).
The fees in the PDF are the owner's examples, not market prices: say so, or show how to calculate a fee. No income promises. No scraping of contacts, no bulk messages without consent.
