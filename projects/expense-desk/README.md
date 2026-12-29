# Expense desk: AI reads, Excel calculates

80 untidy office expenses, one free AI model, three tests. And a small tool that lets the AI sort the notes while Excel does the sums.

## What we found (29 December 2026, model qwen3.5:4b on a computer without a graphics card)

| Test | Result |
|---|---|
| AI adds 5 numbers | right |
| AI adds 10, 20, 40 or 80 numbers, answer only | wrong each time. For 40 it was close (40,080 instead of 40,160). For 80 it said 26,484, the total is 63,914 |
| AI sorts 80 notes into 6 heads | 77 right, 2 marked "Check" by the AI itself, 1 wrong |
| AI writes 10 formulas from plain questions | 5 right. 3 show an error, 2 are wrong without an error |
| The same 10 on a tiny sheet of 6 rows | all 5 wrong formulas were caught |
| After telling the AI twice what was wrong | 7 right |
| A longer prompt with the column list and two sample rows | 6 right, and still 6 after two corrections |

This is one small model on one day. Big chat apps can run Python for sums and may do better. Other models give other numbers: the bigger `qwen3.5:9b` also failed at adding, even with 5 numbers. It sorted 76 of 80 and wrote 7 of 10 formulas right, 8 after corrections. The full records are in `tests/real_run.json` and `tests/real_run-qwen3-5-9b.json`. The formulas were calculated in LibreOffice, not in Microsoft Excel.

## Use it

You need Python 3.10 or newer and [Ollama](https://ollama.com). The model is a download of 3.3 GB.

```
pip install -r requirements.txt
ollama pull qwen3.5:4b
python make_claims.py
python desk.py claims.xlsx
```

`make_claims.py` writes the practice sheet. For your own sheet, the first row needs the headings Date, Name, Note and Amount. `desk.py` writes a new file, `claims-sorted.xlsx`. It never changes yours, and a second run writes `claims-sorted-2.xlsx`, so your corrections stay. It reads values, so a sheet with formulas must have been saved in Excel once.

- **Clean:** dates (day first) and amounts as real values, and a head for each note. Yellow rows need your eyes. Change a head with the list in column E.
- **Summary:** live SUMIFS formulas and a check. It says OK only when all heads add up to all rows and every amount is a number.

The AI gets only the Note column, not the columns with names and amounts. A name inside a note is still there. Everything stays on your computer.

Your own heads: change `HEADS` in `desk.py`.

## The 6-row test, by hand

1. Make a tiny sheet with the same headings and six made-up rows. Choose numbers that you can add in your head.
2. Try the AI's formula there first.
3. Wrong? Tell the AI what came out and what is right. After two tries, write it yourself.

Two conditions need SUMIFS, with an S, and the range to add comes first: `=SUMIFS(D2:D81,B2:B81,"Kabir",E2:E81,"Food")`

## What is free

Checked on 29 December 2026:

- **ChatGPT for Excel and Google Sheets**, an add-in, also works on the Free plan of ChatGPT, with limits ([OpenAI](https://help.openai.com/en/articles/20001063-chatgpt-for-excel-and-google-sheets)).
- **Chat apps:** the free plans of ChatGPT and Claude accept Excel files in the chat, with limits.
- **A model on your own computer**, as here.
- **Need a plan:** Copilot in Excel (Microsoft 365, some office plans include it), Gemini in Google Sheets, Claude for Excel.

We tested only the third way. Do not send other people's data to a chat app without permission.

## Tests

`pytest` runs the tests of the tool. `tests/real_run.py` repeats the three experiments and needs Ollama and LibreOffice.
