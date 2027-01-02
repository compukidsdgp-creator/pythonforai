YOUR FOCUS COACH: PUT THE PHONE DOWN             Python for AI

You type one file, 23 lines. The camera looks at your desk, AI finds your phone in the picture, and a clock counts the seconds.
After 5 seconds a message arrives: Put me down! Back to study.

YOU NEED
  A computer with Windows, Mac or Linux, VS Code, and Python 3.9 or newer (3.12 is a good choice). About 2 GB of free space.
  No camera is needed at the beginning: sample.mp4 takes its place. Later your webcam does the work.
  No account and no key. The message arrives on a practice phone, a window on your computer.

BUILD
  1. Unzip this folder. Double-click start_here.bat (Mac, Linux: sh start_here.sh). The first time it loads large packages: 5 to 10 minutes.
  2. In VS Code: File, Open Folder, build_it. Make an empty file with the name my_focus.py, and follow the video.
  3. Save, then in the terminal:   python my_focus.py        Stop: press Q in the picture window, or close it.
  4. Your own camera: write Camera(0) in the place of Camera("sample.mp4").   Which cameras are there?   python camera.py

  Is it right?   python check_me.py     (7 of 7 means that you solved the challenge, too)
  Mac, Linux: python3 in the place of python.
  Stuck?  The finished file of every step is in the folder "steps". Copy its text into my_focus.py.

THE FIVE USUAL PROBLEMS
  1. No module named 'ultralytics'
     Double-click start_here.bat again and read its last lines. Two Pythons, or a folder .venv? In VS Code: Ctrl+Shift+P, Python: Select Interpreter.
  2. The camera does not open
     Close Zoom, Teams and the browser. Windows: Settings, Privacy and security, Camera, on. A second camera is Camera(1).
     Mac: System Settings, Privacy and Security, Camera: allow Visual Studio Code, then start it again.
  3. The seconds start again and again
     The model misses the phone in some pictures. This is normal. Only the patience line repairs it: elif now - last > 2.
  4. A message in every picture
     told = True is missing, or it does not stand below send(...).
  5. It is slow
     Write yolo26n.pt in the place of yolo26s.pt: faster, but it misses more phones. The laptop on its charger helps, too.

REAL TELEGRAM, IF YOU WANT
  In Telegram open @BotFather (with the blue tick), send /newbot, and copy the token. Send any message to your new bot.
  Open https://api.telegram.org/bot<TOKEN>/getUpdates in the browser and copy the number after "chat":{"id":
  Make a file bot.txt in this folder: the token in line 1, the number in line 2. From now on the message arrives in your Telegram.
  Who has the token can use your bot. Never show bot.txt, and never upload it.

IT CAN BE WRONG
  In our test with 76 photos the model found the phone in 79 of 100 cases. It does not know whether you read a book or a game on the phone.
  A phone that only lies on the desk counts, too. Put it out of the picture: that is the better place for it anyway.

ONLY FOR YOURSELF
  Use it on yourself, or with the clear yes of the person in front of the camera. The pictures stay on your computer and are not saved. Only the text of your message is sent, and only when you use Telegram.
  (The package ultralytics counts its users. start_here switches this off.)

sample.mp4 is made from one photo: "Person looks down at phone" by James Sutton, Unsplash / Wikimedia Commons, CC0. The picture moves like a camera in a hand.
Ultralytics YOLO has the licence AGPL-3.0, and so has this project.
