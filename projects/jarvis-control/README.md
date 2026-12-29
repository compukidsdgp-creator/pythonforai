# Hands for Jarvis: open apps, files and songs with your voice

Say "जार्विस, मेरा रिज़्यूमे खोलो", and the laptop opens `resume.pdf`. This adds three hands to the [first Jarvis project](../jarvis-hindi): apps, files and songs.
"Jarvis" is only the nickname of this project.

**One rule:** it only opens things. It has no code that deletes, sends, buys or switches off. It can hear a word wrongly, and somebody on TV can say its name too.

## Try it without a microphone

You need Python 3.10 to 3.13.

```
pip install -r requirements.txt
python sample_files.py
python hands.py
```

`sample_files.py` puts six harmless practice files and two tunes of our own into your Documents, Downloads and Music folders. It never replaces a file of yours. Then type: `मेरा रिज़्यूमे खोलो`

## Give the hands to Jarvis

1. Set up the first project, [jarvis-hindi](../jarvis-hindi), until it answers you.
2. Copy `hands.py`, `sounds.py` and `jarvis_with_hands.py` into its folder.
3. `pip install pygame-ce`
4. `python jarvis_with_hands.py`, or `python jarvis_with_hands.py --type`

## What you can say

| Say | It opens |
|---|---|
| कैलकुलेटर खोलो, नोटपैड खोलो, पेंट खोलो, ब्राउज़र खोलो | the app |
| मेरा रिज़्यूमे खोलो, बिजली का बिल खोलो, टाइम टेबल दिखाओ | the file whose name sounds most like it. If two are equally good, the newest |
| डाउनलोड फ़ोल्डर खोलो | Downloads, Documents, Desktop, Pictures or Music |
| बारिश वाला गाना चलाओ, कोई गाना चलाओ, गाना बंद करो | a song from your Music folder |

## Make it yours

- **A new app:** one line in `APPS` in `hands.py`: the Hindi word, then the command for Windows, Mac and Linux. What you say is never run as a command, it only chooses a line of this list.
- **More folders:** `LOOK_IN`. **More kinds of files:** `FILES`. Please leave programs (`.exe`, `.bat`, `.py`) out.
- **Words that sound different in English:** `MEANING`, for example रसीद and receipt.

## How it finds an English name from a Hindi word

`sounds.py` takes the vowels out and counts close sounds as one. रिज़्यूमे and resume both become `rsm`. This is only for names of things. For orders such as डिलीट it compares letters, because कार्ड and ख़रीदो both become `krd`: an earlier version refused to open an admit card.

## How we tested

- `tests/test_hands.py`: on Windows, Mac and Linux. `tests/heard.json` has what Whisper wrote for 26 commands in two computer voices on 29 December 2026. The first version did 24 of them right, this one does all 26. Your voice, your microphone and noise can give other results.
- `tests/real_windows.py`: a real run on Windows Server 2025. The apps, the files, the folder and the song really opened.

## Good to know

- Loud music hides your voice. The songs play quietly, and headphones are best.
- On Linux the four apps are the ones of the Gnome desktop. Change them if you use another one.

Libraries: [pygame-ce](https://github.com/pygame-community/pygame-ce) (LGPL). Code in this folder: MIT licence. Python for AI, https://pythonforai.in
