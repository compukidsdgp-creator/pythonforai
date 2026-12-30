# Practical rework (owner, 30 Dec 2026: "yes and if needed re-work on the other un-approved videos")

The owner found the lead form video easy but not practical enough for a freelancer. New standard for every project video that is not approved yet:
1. The REAL program is seen running (recorded by `studio/record/<video>.py` with record.yml), not drawn pages. Drawn worlds stay for the cold open and the run-through.
2. The full setup is shown early and step by step, with every command (also Ollama).
3. Nothing is promised that the setup cannot do. A test link for a phone is shown, and what a permanent setup needs.
4. Series "for freelancers": at least one minute on the client: what to change (client.toml), a 5-minute demo, what to agree in writing. No income promises.
5. Difficult words are explained in the sentence where they first appear.

Order: 1 pfa_lead_form (remake), 2 pfa_mini_crm (remake), 3 pfa_whatsapp_bot (real screens, freelancer part, then first render), 4 pfa_ai_excel (real sheet, exact prompt, setup), 5 pfa_jarvis_control (real Windows screens), 6 pfa_ai_faceoff (only the missing install command on screen). Then new videos, built to the same standard.
Done (30 Dec 2026, rendered to the private Drive, waiting for his approval): 1 lead form (7.8 min), 2 mini CRM (7.5), 3 WhatsApp bot (8.0), 4 AI in Excel (6.8), 5 Jarvis control (6.7), 6 AI comparison (only the last screen), 7 the four older videos (`studio/add_live.py`, run it again after their make_*.py).
Tools made for it: `record.yml` (Linux, real AI), `record-windows.yml` (a real Windows desktop), `studio/screens.py` (plays the pictures). A picture that does not load now stops the render: reels had shown white boxes.

## Look back at the first four (lead form, mini CRM, WhatsApp, Excel)
| | first real screen | win every | length | doing |
|---|---|---|---|---|
| all four | 16 to 31 s after the start | under 100 s | 6.8 to 8.0 min | 55% or more |
What the student reviewers found again and again, so check it while writing: (1) say in the first real scene whose problem it is and that the data is invented; (2) name the file and the place that must be changed; (3) say which file or window to open at the end of the setup; (4) no promise like "works everywhere", say "you can try it with"; (5) the mistake must not be repaired by a rule that the viewer never sees. Script length: aim for 5.7 minutes of estimate, it becomes about 6.8 real minutes.
7. Approved videos (owner said yes, 30 Dec 2026): add a "See it working" part of about 20 seconds right after the intro in pfa_phone_distraction, pfa_person_alert, pfa_weather_alert, pfa_claude_cronjob. Leave everything else unchanged. Real recordings; the two camera videos use a sample picture and say so on screen. They need his approval again.

## First new video to the protocol: pfa_support_desk (30 Dec 2026)
What helped and should be done again: (1) run the real AI on 30 cases and read every answer: the best scene of the video came from a mistake that no check had seen; (2) let the reviewer look for bugs in the code too, he found five; (3) text strips are too thin for reels, use cards of about 580 x 560; (4) the AI writes another draft on every computer: say it on the screen; (5) never delete the pictures in the repository while a recording runs.

## Look back at mini CRM, WhatsApp, support desk, quotation (30 Dec 2026)
Worlds, mistakes and challenges are all different, setup and limits are complete, no repair needed. Two things repeat: support desk and quotation both tease "our AI made a mistake" in the hook, and "five steps on five cards" stands in both. So the invoice video opens with a test result, has no AI, and shows the steps as market stalls. For the next ones: another opening again (a person's question, a wrong day, a before and after), and another form for the steps.
