"""Your report comes by itself, every day.
  python every_morning.py 07:13     every day at 7:13
  python every_morning.py off       no more
Windows: a task in the Windows Task Scheduler, with the name "My morning report". The computer must be on. Was it off at 7:13? Then the report comes soon after you switch it on.
Mac and Linux: it shows you the line for crontab."""
import re
import shlex
import subprocess
import sys
from pathlib import Path

HERE, NAME = Path(__file__).resolve().parent, "My morning report"


def plan(time):
    """What Windows is asked to do: start my_report.py in this folder, without a black window, on battery, too."""
    quote = lambda x: "'" + str(x).replace("'", "''") + "'"
    python = Path(sys.executable).with_name("pythonw.exe")
    return (f"$a = New-ScheduledTaskAction -Execute {quote(python if python.exists() else sys.executable)} -Argument 'my_report.py' -WorkingDirectory {quote(HERE)}; "
            f"$t = New-ScheduledTaskTrigger -Daily -At {quote(time)}; $s = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable; "
            f"Register-ScheduledTask -TaskName {quote(NAME)} -Action $a -Trigger $t -Settings $s -Force | Out-Null")


def main(word):
    off = word.lower() == "off"
    m = re.fullmatch(r"([01]?\d|2[0-3]):([0-5]\d)", word)
    if not off and not m:
        return "Write the time like this:  python every_morning.py 07:13"
    if not off and not (HERE / "my_report.py").exists():
        return "my_report.py is not in this folder yet."
    time = "" if off else f"{int(m[1]):02d}:{m[2]}"
    if sys.platform != "win32":
        print(f"Open your plan with   crontab -e   and " + ("delete the line with my_report.py" if off else f"add this line:\n{int(m[2])} {int(m[1])} * * * cd {shlex.quote(str(HERE))} && {shlex.quote(sys.executable)} my_report.py\nWithout a screen the practice phone cannot open: use this with your own Telegram bot (bot.txt)."))
        return 0
    do = f"Unregister-ScheduledTask -TaskName '{NAME}' -Confirm:$false" if off else plan(time)
    print("One moment, Windows needs a few seconds ...", flush=True)
    r = subprocess.run(["powershell", "-NoProfile", "-Command", "$ErrorActionPreference = 'Stop'; " + do], capture_output=True, text=True)
    if r.returncode:
        return "Windows said no: " + (r.stderr.strip().splitlines() or ["?"])[0]
    print("Switched off." if off else f"Done. The report comes every day at {time}.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv) == 2 else ""))
