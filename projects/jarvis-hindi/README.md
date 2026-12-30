# My Jarvis: a Hindi voice assistant on your laptop

Say "जार्विस, अभी समय क्या हुआ है?" and it answers in Hindi. It hears, thinks and talks on your own laptop, so there is no API key, no bill and no daily limit.
"Jarvis" is only the nickname of this project. Change `NAME` in `jarvis.py` to call it anything you like.

| Part | File | Tool |
|---|---|---|
| Ears | `ears.py` | faster-whisper, model `small` |
| Skills | `skills.py` | Python: time, date, weather, notes, open a website |
| Brain | `brain.py` | Gemma 3 (4B) with Ollama |
| Voice | `mouth.py` | Kokoro, voice `hm_omega` |
| Face | `face.py` | a small window made with tkinter |

## You need
- Windows, Mac or Linux, Python 3.10 to 3.13, and a microphone
- 8 GB RAM, better 16. In our run the program used about 1.5 GB and the AI model 2.9 GB. With less, use `gemma3:1b` in `brain.py`: it is faster, but its answers are weaker
- About 8 GB of free space. The models (a little over 5 GB) are downloaded once

## Build it yourself first (the video)
In the folder `build_it` you type your own Jarvis, 24 lines, in one empty file. `ears.py`, `mouth.py` and `face.py` are ready there, you only import them.
1. Install Python 3.12 from https://python.org (tick "Add python.exe to PATH") and Ollama from https://ollama.com/download
2. **Windows:** double-click `start_here.bat`. **Mac and Linux:** `sh start_here.sh`. It installs the packages, downloads the AI model (about 4.6 GB), the ears (about 250 MB) and the voice (about 350 MB), and checks your microphone. If something is missing, it says what, and what to do.
3. Make the file `my_jarvis.py` and follow the video. Stuck? The file of every step is in `build_it/steps`
4. `python check_me.py` looks at your own Jarvis: what works already, and a hint for what does not. 7 of 7 means that you also solved the challenge alone.

**The five usual problems**
| What you see | What helps |
|---|---|
| `python` or `pip` is not recognized | Install Python again with "Add python.exe to PATH", then open a new terminal |
| `No module named ...` | Double-click `start_here.bat` again. Is `my_jarvis.py` in the same folder as `ears.py`? |
| It stays on "Listening" | Windows: Settings, Privacy, Microphone, allow desktop apps. Then choose the right microphone in the sound settings |
| Connection error, or model not found | Start the Ollama app, then `ollama pull gemma4:e2b` |
| `IndentationError` | Lines inside `if`, `elif`, `else` and `while` stand 4 spaces further in. Select them and press Tab |

To run a step file, copy it next to `ears.py` under a new name, so that your own file stays: `copy steps\step3_time.py try_step.py` on Windows, `cp steps/step3_time.py try_step.py` on Mac and Linux, then `python try_step.py`. On Mac and Linux the command is often `python3`. If Jarvis stops with a connection error, start Ollama; if the model is not found, run `ollama pull gemma4:e2b`. To stop Jarvis, close his window.
Steps: 1 it speaks, 2 it hears, 3 it tells the time, 4 repair, 5 it opens YouTube, 6 it thinks and keeps listening, 7 your own voice and rule, 8 the answer of the challenge.

**Why these models?** We asked six questions in a real voice (30 December 2026, 4 processor cores). The usual Whisper `small` wrote "चान्त" for "चाँद" and "गव्राहत" for "घबराहट", and the AI then answered nonsense. [whisper-small-vaani-hindi](https://huggingface.co/ARTPARK-IISc/whisper-small-vaani-hindi) by ARTPARK at IISc Bangalore needed 1.5 seconds (Linux) to 3 seconds (Windows) for a question and understood all six, with only one word spelled differently. Gemma 4 (E2B) answered in 2 to 3 seconds, Gemma 3 (4B) in 5 to 6.
**Little memory?** Gemma 4 E2B needs about 5 GB while it thinks. With 8 GB RAM, close the browser, or try `gemma3:1b` and leave out `think=False` (faster, but its answers are weaker).

## Start the full version
This is the same idea with more skills, a check for its name, and memory for the last three talks.
1. `pip install -r requirements.txt`
2. Install Ollama from https://ollama.com/download, then run `ollama pull gemma3:4b`
3. Try it without a microphone: `python jarvis.py --type`
4. Talk to it: `python jarvis.py`. Wait for the window, then start with the name: "जार्विस, …"

On Linux, also install `libportaudio2` and `python3-tk`. On a Mac, allow the terminal to use the microphone.
Change `CITY` in `skills.py` for your own weather.

## Good to know
- **It takes a moment.** On a 4-core computer, after you stop talking, the time came in about 5 to 7 seconds and AI answers in about 9 to 17 (two runs on 28 December 2026). The first question can be slower.
- **It can hear a word wrongly**, and a small AI model can be wrong. Check anything important yourself.
- **The microphone stays open while the window is open.** Sound is not saved and does not leave the laptop. Tell the people around you, and close the window when you do not need it.
- **Internet** is used only for the downloads, the weather skill (it sends the city) and opening a website.

## Add a skill
Write a function in `skills.py` that takes the sentence and returns the answer. Then add one line at the top of `SKILLS` with the words that should call it. The first line that fits gets the job.

## Tests
`pip install pytest`, then `pytest -q`. No microphone, internet or AI model needed. `tests/heard.json` has what Whisper really wrote for 12 Hindi sentences in two computer voices. The first version sent 4 of the 16 commands to the right skill. The word list raised that to 10, and forgiving word matching to 16.
`tests/real_talk.json` is the talk from the video: what was said, heard and answered.

## Credits and licence
[faster-whisper](https://github.com/SYSTRAN/faster-whisper) (MIT), [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M) (Apache 2.0) with [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx) (MIT), Hindi ears of `build_it`: [ARTPARK-IISc](https://huggingface.co/ARTPARK-IISc/whisper-small-vaani-hindi) (Apache 2.0, converted to int8), Gemma 3 by Google (Gemma terms of use), Gemma 4 by Google (Apache 2.0), [Ollama](https://ollama.com) (MIT). Weather data by [Open-Meteo.com](https://open-meteo.com/), CC BY 4.0, free for non-commercial use. Code in this folder: MIT licence.
