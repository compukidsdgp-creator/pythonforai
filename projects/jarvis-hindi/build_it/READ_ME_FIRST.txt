YOUR OWN JARVIS IN HINDI                         Python for AI

YOU NEED
  A laptop with 8 GB of memory (16 is better), about 8 GB of free space,
  a microphone, and internet for the first start.
  Python 3.12 (python.org, tick "Add python.exe to PATH"), VS Code, and Ollama (ollama.com).
  Python 3.14 is too new for some packages.

START
  Windows:      double-click start_here.bat
  Mac, Linux:   sh start_here.sh
  It installs the packages, downloads the AI model, the ears and the voice, and checks your microphone.
  Windows may warn you, because the file comes from the internet. You can open it with Notepad and read it first.
  Or type these two lines in the terminal yourself:
      python -m pip install -r requirements.txt
      python get_ready.py

BUILD
  In VS Code open this folder (build_it), make the empty file my_jarvis.py, and follow the video.
  Run it:       python my_jarvis.py
  Test it:      python check_me.py        (7 of 7 means that you solved the challenge too)
  Stuck?        The finished file of every step is in the folder "steps".

THE FIVE USUAL PROBLEMS
  1. 'python' is not recognized
     Install Python again, tick "Add python.exe to PATH", and open a new terminal.
  2. No module named ...
     Run start_here.bat again. my_jarvis.py must be in the same folder as ears.py.
  3. It stays on "Listening"
     Windows: Settings, Privacy, Microphone: allow desktop apps. Then choose the right microphone in the sound settings.
  4. IndentationError
     Lines inside if, elif, else and while stand 4 spaces further in. Select them and press Tab.
  5. Failed to connect to Ollama, or model not found
     Open the Ollama app, then:  ollama pull gemma4:e2b

GOOD TO KNOW
  An AI can be wrong and sound very sure. Check what matters.
  The microphone listens only while the window of Jarvis is open.
