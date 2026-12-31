YOUR OWN UPI SHIELD                              Python for AI

It reads the QR code in a photo and says in big letters what the code really does.
It pays nothing, and it sends nothing anywhere.

YOU NEED
  A computer, internet for the first start,
  Python 3.12 (python.org, tick "Add python.exe to PATH") and VS Code.

START
  Windows:      double-click start_here.bat
  Mac, Linux:   sh start_here.sh
  Windows may warn you, because the file comes from the internet. You can open it with Notepad and read it first.
  Or type these two lines in the terminal yourself:
      python -m pip install -r requirements.txt
      python get_ready.py

BUILD
  In VS Code open this folder (build_it), make the empty file my_shield.py, and follow the video.
  Run it:       python my_shield.py      (Mac, Linux: python3 my_shield.py)
                Cancel in the window for photos stops the program.
  Test it:      python check_me.py        (7 of 7 means that you solved the challenge too)
  Stuck?        The finished file of every step is in the folder "steps".
                Copy its text into my_shield.py. The steps do not run inside their folder.

THE FIVE USUAL PROBLEMS
  1. 'python' is not recognized
     Install Python again, tick "Add python.exe to PATH", and open a new terminal.
  2. No module named cv2 (or photo)
     Run start_here.bat again. my_shield.py must be in the same folder as photo.py.
  3. KeyError: 'am'
     This code names no amount. Use the line  cost = "Rs " + parts["am"][0] if "am" in parts else "money"
  4. IndentationError
     Lines inside if, else and while stand 4 spaces further in. Select them and press Tab.
  5. The program seems to hang
     A window is open, perhaps behind VS Code. Close it, and the program goes on.

YOUR OWN PHOTOS
  Take a straight, sharp photo of a code, send it to your computer and choose it in the window.
  For your own shop: write your UPI ID in MY_ID. Keep this file on your own computer.

GOOD TO KNOW
  Green means only: this is the UPI ID that you wrote in MY_ID. It never means "this seller is honest".
  Red means: money will go out. In an honest shop that is normal. Read the name and the amount in your UPI app, then pay.
  Yellow means: no UPI link was found. Some shops use Bharat QR, a payment code that begins with 000201. This program does not read it.
  Is your own code red? A shop code can have another UPI ID than you. Look it up in the app of your payment provider.
  To RECEIVE money you scan nothing and type no UPI PIN.
  Money gone? Call 1930 at once, and report it on cybercrime.gov.in. Tell your bank too.
