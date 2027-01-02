JARVIS GETS HANDS                               Python for AI

YOU NEED
  Windows (Mac and Linux: see below), a microphone, and internet for the first start.
  Python 3.12 (python.org, tick "Add python.exe to PATH") and VS Code.
  Python 3.14 is too new for some packages.

START
  Windows:      double-click start_here.bat
  Mac, Linux:   sh start_here.sh
  It installs the packages, downloads the ears and the voice (about 600 MB, only once), makes three practice files and checks your microphone.
  Windows may warn you, because the file comes from the internet. You can open it with Notepad and read it first.

HAVE YOU BUILT JARVIS IN THE FIRST VIDEO?
  Copy your own my_jarvis.py into this folder, over the small one. He keeps his AI. For him the lines below else are:
      answer = my_hands.do(text)
      if not answer:
          (your three lines with talk, reply and answer, one step further in)
  And above while True:  ears.HINT = "जार्विस, नोटपैड खोलो। रिज़्यूमे खोलो।"
  The whole file is in steps/my_ai_jarvis_with_hands.py. He needs Ollama, as in the first video, and: python -m pip install ollama
  If not: the small my_jarvis.py in this folder is ready. He knows the time and YouTube, without an AI.

BUILD
  In VS Code: File, Open Folder, build_it. Make the empty file my_hands.py and follow the video.
  Hindi words to copy are in words.txt
  Run it:       python my_hands.py     (steps 1 and 2)
                python my_jarvis.py    (from step 3)
  Test it:      python check_me.py     (6 of 7: the hands are right. 7 of 7: you solved the challenge, too)
  Stuck?        The finished file of every step is in the folder "steps". Copy it next to ears.py and name it my_hands.py

THE USUAL PROBLEMS
  1. Jarvis says "यह मुझे अभी नहीं आता"
     Look into his window: what did he hear? Is that word in your list? Say खोलो, दिखाओ or चलाओ.
     He wrote it wrongly? Put the word into ears.HINT in my_jarvis.py. In our test the ears wrote नोटपेट and रिजू में, and with the hint नोटपैड and रिज़्यूमे. For पेंट they once wrote पैंट (trousers): add "पेंट खोलो।" to the hint, too.
  2. ModuleNotFoundError: No module named 'my_hands'
     The file is not saved, has another name, or is in another folder.
  3. FileNotFoundError after an app
     Windows does not know this program. Press the Windows key and R and try the name there first.
  4. IndentationError
     Lines inside def, for and if stand 4 spaces further in. Select them and press Tab.
  5. He opens a wrong file
     Say one more word of the name. Or give the file a name that you can say. Numbers and words that only mean the same (बिल and Receipt) are not found.

GOOD TO KNOW
  He only opens. No line can delete, send or switch off anything, and programs (.exe) are never searched, only the apps in your list.
  He looks in Desktop, Documents, Downloads, Music and in the folder practice. Change that in my_files.py, the line FOLDERS.
  Words for the clock come first: a file called Timetable is not found while "टाइम" in my_jarvis.py means the clock.
  While a song with words is playing, he hears the singer, too. Headphones help.
  The microphone listens only while the window of Jarvis is open.

MAC AND LINUX
  Write  import mac_start  as the first line of my_hands.py. Then os.startfile works, and opens TextEdit, Calculator and Preview.
  On Linux also: sudo apt install libportaudio2 python3-tk. We filmed and tested with Windows.
