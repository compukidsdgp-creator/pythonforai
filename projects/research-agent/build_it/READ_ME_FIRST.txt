YOUR OWN RESEARCH AGENT                          Python for AI

You ask a question. An AI on your own computer searches Wikipedia, reads, keeps notes,
and writes a short report. Every sentence names its proof, and you can open it.

YOU NEED
  A computer with 16 GB RAM (with 8 GB close all other programs, it can be slow), and about 8 GB of free space,
  Python 3.12 (python.org, tick "Add python.exe to PATH"), VS Code, and Ollama (ollama.com).
  No account, no key, no payment. The AI model comes once, about 7 GB. You have it already if you built Jarvis with us.

START
  Windows:      double-click start_here.bat
  Mac, Linux:   sh start_here.sh
  Windows may warn you, because the file comes from the internet. You can open it with Notepad and read it first.
  Or type these lines in the terminal yourself:
      python -m pip install -r requirements.txt
      ollama pull gemma4:e2b
      python get_ready.py

BUILD
  In VS Code open this folder (build_it), make the empty file my_agent.py, and follow the video.
  Run it:       python my_agent.py       (Mac, Linux: python3 my_agent.py)
                Ctrl + C stops it.
  Test it:      python check_me.py       (7 of 7 means that you solved the challenge too)
  Stuck?        The finished file of every step is in the folder "steps".
                Copy its text into my_agent.py. The steps do not run inside their folder.

WHAT IS IN THE THREE READY FILES
  brain.py      sends your list to the AI model and brings back its answer. The rules for the AI are there, in English. Read them.
  hands.py      search, read, note: plain Python and the free Wikipedia interface.
  proof.py      the red pen. It compares words, numbers and a "not". It does not understand them.

THE FIVE USUAL PROBLEMS
  1. 'python' is not recognized
     Install Python again, tick "Add python.exe to PATH", and open a new terminal.
  2. The brain does not answer
     Open the Ollama app, then run your program again.
  3. The model is missing
     Type:  ollama pull gemma4:e2b
  4. No module named brain (or hands, proof)
     my_agent.py must be in the same folder as brain.py.
  5. IndentationError
     Lines inside for and if stand 4 spaces further in. Select them and press Tab.

GOOD TO KNOW
  The first answer is slow, because the model is loaded into the memory. Our test computer, without a graphics card, needed about 50 seconds for a whole report.
  Your answers can differ from the video: Wikipedia changes, and another computer can choose other words.
  OK means: the words of this sentence are in its proof. It does not mean: this is true. Open the proof and read it, and the sentences around it.
  Not for news, health or money. Wikipedia can be wrong, and a small AI model can leave out an important word.
  Wikipedia texts are free to use under CC BY-SA 4.0: name the page when you copy a sentence.
  The search words and the names of the pages go to Wikipedia, and the search words can repeat your question. So ask nothing private.
  The notes and the report stay on your computer. No AI company gets anything.
  Does the agent do the same step again and again? The line  talk += [step, result]  is missing, or it is not inside the loop.
  Does the program wait at "Open proof number:"? Type a number and press Enter. Enter alone ends the program.
