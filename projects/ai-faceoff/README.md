# One prompt, three AIs: who builds the best app?

Gemini, ChatGPT and Claude got the same prompt once: a web app that splits the costs of a trip. The three answers are in `answers/`, unchanged. Twelve tests use each app like a person with a phone.

| App | Tests passed | Not passed |
|---|---|---|
| ChatGPT | 11 of 12 | fewest possible payments (5, where 4 are enough) |
| Claude | 12 of 12 | |
| Gemini | 11 of 12 | fewest possible payments (5, where 4 are enough) |

One prompt, one try, one day: 29 December 2026. Another day, another model or a second try can give another result, so this is not a ranking of the three AIs.

## Please know this

- This channel makes its videos with the help of Claude. Claude is also in this comparison. So everything is open: the prompt, the three answers, the tests and the results. Run them yourself.
- The test list comes from a separate Claude helper that had seen only the prompt (`tests/LIST.md`).
- ChatGPT and Gemini were asked in their apps by the owner of the channel. We did not note which model answered. Claude's answer comes from the model claude-sonnet-5-6, through a helper that saw only the prompt and wrote the file once.
- The trip in test 4 was made to show the difference. In 2,000 random trips of 6 friends, the shortcut that ChatGPT and Gemini use needed an extra payment only 18 times (`how_often.py`). And nobody ever pays a wrong amount.

## Run the tests

You need Python 3.10 or newer.

```
pip install -r requirements.txt
playwright install chromium
python faceoff.py
```

To test another app: save its HTML file in `answers/`, and tell `apps.py` the names of its fields.

## Files

`apps.py` how to use each app · `faceoff.py` the twelve tests · `how_often.py` how much the shortcut matters · `tests/real_run.json` our result · `PROMPT.md` the prompt

Names and numbers in the tests are invented. The three apps were written by the three AIs. Our own code has the MIT licence.
