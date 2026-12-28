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
- About 5 GB of free space. The models are downloaded once

## Start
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
[faster-whisper](https://github.com/SYSTRAN/faster-whisper) (MIT), [Kokoro](https://huggingface.co/hexgrad/Kokoro-82M) (Apache 2.0) with [kokoro-onnx](https://github.com/thewh1teagle/kokoro-onnx) (MIT), Gemma 3 by Google (Gemma terms of use), [Ollama](https://ollama.com) (MIT). Weather data by [Open-Meteo.com](https://open-meteo.com/), CC BY 4.0, free for non-commercial use. Code in this folder: MIT licence.
