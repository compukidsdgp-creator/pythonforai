# Day 1: Jarvis against the leading videos (30 Dec 2026)
Source: official YouTube data (`tools/yt/compare.py`, workflow compare.yml). 219 videos found, 104 fit the topic, the 26 with most views a day kept, 4,935 comments counted by word lists.
**Limit:** titles, chapters, numbers and comments were read. The videos themselves were not watched, so this says what a video contains, not how good it is. Word counts are rough.

## Seven checks (1 = shown publicly, 0 = not shown)
| Video | Views | Demo in the first minute | Does visible things on the PC | Viewer writes the code | Setup step by step | Help with errors | No API key | Proof at the end | Sum |
|---|---|---|---|---|---|---|---|---|---|
| **Ours** | - | 1 | 0 | 1 | 1 | 0 | 1 | 0 | **4** |
| Zubair Trabzada, 100% local (Oct 2026) | 401,727 | 1 | 1 | 0 | 1 | 0 | 1 | 0 | 4 |
| CodeWithHarry, Project 1 (2019, Hindi) | 3,638,541 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 4 |
| Eric Tech (Nov 2026) | 327,353 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 3 |
| ZEON FLOW (27 Dec 2026) | 47,798 | 1 | 0 | 0 | 1 | 1 | 0 | 0 | 3 |
| Thanh-y David Nguyen (Sep 2026) | 266,173 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 3 |
| Tech With Tim (Nov 2026) | 95,008 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 3 |
| CodeWithHarry, OpenAI (2023, Hindi) | 1,469,660 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 3 |
| Daulat Hussain (Nov 2026) | 131,955 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 3 |
| TECH GPT (21 Dec 2026) | 241,238 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 2 |
| J.A.R.V.I.S 5.0 (Nov 2026) | 314,387 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 2 |

## What viewers say
- Stuck: 443 of 4,935 comments (9%); 25% at CodeWithHarry 2019, 22% at FatihMakes, 20% at J.A.R.V.I.S 5.0. Usual reasons: `py` or `pip` not recognised, a missing module, pyaudio, no microphone, stays on "Listening".
- API key, cost, free: 280 comments. Own laptop strong enough: 141. "It works" or "I made it": 106.
- Asked for: "step by step from zero", "a better video for those who do not understand and want to learn"; one viewer says that prompts alone make us "users, not creators".
- Our chance: most new videos install a finished Jarvis. Few let the viewer build and understand it, and hardly any recent one in Hindi.

## The 5 biggest gaps, and the repair for day 2
1. **Setup can lose half the students.** One-click `start.bat` (and a Mac/Linux file), `get_ready.py` as a doctor that names the problem and the repair, and a short "If it does not work" part for the 5 usual errors, on film.
2. **Our Jarvis does nothing visible.** One more build step: "यूट्यूब खोलो" really opens it (`webbrowser`, about 3 lines), shown in the opening. The next video goes on from there.
3. **Too slow.** Filmed waits: time 7 to 9 s, AI 16 s, the first answer 32 s. Load the model before the first question, speak the first sentence while the rest is being written, measure again.
4. **No proof at the end.** `check_me.py` tests the student's own file and the challenge, and shows "You can build this alone" only when it is true.
5. **Typing starts too late.** First code at 1:56. Shorten plan and setup, first line before 1:20. "100% local, no API key" belongs into title and thumbnail.
Length must not grow: stay below 10 minutes.
