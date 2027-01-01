# A research agent that shows its proof

Ask a question. The agent decides by itself what to search, what to read and what to write down. Then it writes a short report, and **every sentence stands next to a real quote**. No API key, no bill: the AI model runs on your own computer, the pages come from Wikipedia.

| File | What it is |
|---|---|
| `agent.py` | The loop: ask the AI for the next step, do it, tell the AI the result. At most 14 rounds |
| `tools.py` | The hands: `search`, `read`, `note` |
| `check.py` | The red pen: Python looks for every sentence of the report in the quotes |
| `tests/real_run.json` | Our three real runs, with every step |


## Build it yourself (the lesson of the video)

The folder [`build_it`](build_it) is the small version: you type 16 lines in an empty file `my_agent.py`, in six steps. Start with `READ_ME_FIRST.txt`.

```
.\start_here.bat
python my_agent.py
python check_me.py
```

On a Mac or Linux: `sh start_here.sh` and `python3`. The rest of this page is about the longer version, which also repairs its own report.

## You need
- Python 3.10 or newer, and 8 GB RAM, better 16. The model took about 4 GB in our run
- [Ollama](https://ollama.com/download) and the open model Qwen 3.5 with 4 billion parameters, a download of 3.3 GB

## Start
```
pip install requests
ollama pull qwen3.5:4b
python agent.py "Why do cats purr?"
```
Before you use it often, put your own project page or e-mail into `HEADERS` in `tools.py`. Wikipedia wants to know who is asking.
The report is also saved in the folder `reports`.

## Our run on 29 December 2026
On a computer with 4 processor cores and without a graphics card:

| Question | Steps | Pages | Sentences | Time |
|---|---|---|---|---|
| Octopuses are colour-blind. How do they still match the colours around them? | 7 | 2 | 6 | 217 s |
| Why do cats purr? | 14 | 5 | 6 | 356 s |
| Why do we yawn? | 14 | 1 | 13 | 495 s |

Your time and your report will be different. An almost identical version needed only 98 to 172 seconds a few hours earlier.

## Why it cannot invent a quote
`read` gives every sentence of a page a number. The AI does not write the note, it only names the number, and Python copies the sentence. At the end `check.py` compares the words:
- a wrong quote number is corrected,
- a sentence without proof goes back to the AI once,
- what still has no proof is taken out.

We built it this way after our first versions. One of them wrote that octopuses "hide perfectly even in the dark". No note said that.

## Good to know
- **Python compares words, not the meaning.** A sentence can use the words of a quote and still be wrong. For anything important, read the quotes.
- Wikipedia can be wrong or old. This agent is not for news, and not for health, legal or money questions.
- A small model is not always clever. In the third run it read only one page, and twice the limit of 14 rounds had to stop it.
- It asks Wikipedia only a few times for each question. Do not run hundreds of questions in a row.

## Add your own tool
For example, a search in your own text files. The AI reads the description and decides when to use it. Your files stay on your computer.

1. At the end of `tools.py`:
```python
from pathlib import Path
def my_notes(word):
    for f in Path('my notes').glob('*.txt'):
        text = f.read_text('utf-8')
        if word.lower() in text.lower():
            pages[f.name] = cut(text)
            return numbered(f.name)
    return 'Nothing found.'
```
2. In `TOOLS` in `agent.py`: `tool("my_notes", "Search my own notes.", word="one word"),`
3. In `do()`, below the line for `note`: `if name == "my_notes": return tools.my_notes(args["word"])`

`pages` makes the sentences of your file quotable, exactly like a Wikipedia page.

## Tests
`pip install pytest`, then `pytest -q`. No internet and no AI model needed. They run on Windows and Linux.

## Credits and licence
Code: MIT licence. [Qwen 3.5](https://ollama.com/library/qwen3.5) by Alibaba (Apache 2.0), [Ollama](https://ollama.com) (MIT). Quotes in the reports and in `tests/real_run.json`: Wikipedia authors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), from the pages Cephalopod, Mimic octopus, Purr, Cat communication, Human interaction with cats, Infrasound and Yawn.
