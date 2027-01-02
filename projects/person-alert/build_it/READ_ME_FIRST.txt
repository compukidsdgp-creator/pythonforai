YOUR DOOR GUARD: WHO IS AT MY DOOR?              Python for AI

You type one file, 24 lines. A camera looks at your door, AI finds people in the picture, and a message with a photo arrives on your phone.

YOU NEED
  A computer with Windows, Mac or Linux, VS Code, and Python 3.9 or newer (3.12 is a good choice). About 2 GB of free space.
  No camera is needed at the beginning: door.mp4 takes its place. Later an old Android phone or your webcam does the work.
  No account and no key. The message arrives on a practice phone, a window on your computer.

BUILD
  1. Unzip this folder. Double-click start_here.bat (Mac, Linux: sh start_here.sh). The first time it loads large packages: 5 to 10 minutes.
  2. In VS Code: File, Open Folder, build_it. Make an empty file with the name my_guard.py, and follow the video.
  3. Save, then in the terminal:   python my_guard.py        Stop: press Q in the picture window, or close it.

  Is it right?   python check_me.py     (7 of 7 means that you solved the challenge, too)
  Mac, Linux: python3 in the place of python.
  Stuck?  The finished file of every step is in the folder "steps". Copy its text into my_guard.py.

AN OLD ANDROID PHONE AS THE CAMERA
  1. Install the free app IP Webcam (by Pavel Khlebovich, with advertisements) from the Play Store.
  2. In the app, Local broadcasting: set a login and a password. Without them everybody in your Wi-Fi can watch.
  3. Start server. At the bottom the app shows an address, for example http://192.168.1.7:8080
  4. Phone and computer in the same Wi-Fi. In my_guard.py write your own address, and /video at its end:
         camera = Camera("http://login:password@192.168.1.7:8080/video")
     Do not use the signs @ : / in this password. Do not upload my_guard.py while the password is in it.
  5. Keep the phone on its charger.
  Want to try it without a phone?   python practice_camera.py   plays one. Open a second terminal (the plus sign) for my_guard.py,
         with   camera = Camera("http://127.0.0.1:8080/video")
  An iPhone: this app does not exist there. Use your webcam, Camera(0).

THE FIVE USUAL PROBLEMS
  1. No module named 'ultralytics'
     Double-click start_here.bat again and read its last lines. Two Pythons, or a folder .venv? In VS Code: Ctrl+Shift+P, Python: Select Interpreter.
  2. The phone does not answer
     Same Wi-Fi? Server started? Does the address end with /video? Open the address in the browser of the computer: you must see the picture there first.
  3. A message in every picture
     last = now is missing, or it does not stand below send(...).
  4. Only a foot or an elbow in the photo
     seen > 10 is missing in the if. A higher number waits longer.
  5. It is slow
     Write yolo26n.pt in the place of yolo26s.pt: faster, but it misses more people. The laptop on its charger helps, too.

REAL TELEGRAM, IF YOU WANT
  In Telegram open @BotFather (with the blue tick), send /newbot, and copy the token. Send any message to your new bot.
  Open https://api.telegram.org/bot<TOKEN>/getUpdates in the browser and copy the number after "chat":{"id":
  Make a file bot.txt in this folder: the token in line 1, the number in line 2. From now on the photo arrives in your Telegram.
  Who has the token can use your bot. Never show bot.txt, and never upload it.

IT CAN BE WRONG
  The model can miss a person in the dark, far away or half hidden, and it can take a coat for a person.
  It works only while your computer is on and the program runs. It is a learning project, not an alarm system.

ONLY YOUR OWN DOOR
  Point the camera at your own door or room. Tell the people who live there. Never hide it, and never film the street, the neighbours, a bathroom or another person's room.
  The photos lie in the folder photos on your computer. Delete them when you do not need them. With Telegram, text and photo go through its servers.
  (The package ultralytics counts its users. start_here switches this off.)

door.mp4 is made from one photo: "Massey Hall entrance" by Verne Ho, Unsplash / Wikimedia Commons, CC0. Only the camera moves, the picture is not changed.
Ultralytics YOLO has the licence AGPL-3.0, and so has this project.
