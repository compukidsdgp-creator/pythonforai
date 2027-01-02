"""Is everything ready?   python get_ready.py"""
import subprocess
import sys


def stop(problem, repair):
    print(f"\n  [ ] {problem}\n      DO THIS: {repair}\n")
    sys.exit(1)


print("\n  Getting your shop bot ready\n")
if sys.version_info < (3, 10):
    stop(f"Python {sys.version.split()[0]} is too old.", "install Python 3.12 from python.org.")
print(f"  [x] Python {sys.version.split()[0]}")
for name in ("requests",):
    try:
        print(f"  [x] {name} {__import__(name).__version__}")
    except ImportError:
        stop(f"The package {name} is missing.", "python -m pip install -r requirements.txt")
import requests  # noqa: E402

from ai import MODEL, OLLAMA  # noqa: E402

try:
    have = [m["name"] for m in requests.get(OLLAMA.split("/api")[0] + "/api/tags", timeout=10).json()["models"]]
except requests.RequestException:
    stop("Ollama does not answer. It is the program that runs the free AI model.", "install it from ollama.com, start it once, then run this file again.")
print("  [x] Ollama is running")
if MODEL not in have:
    print(f"  ... The AI model {MODEL} comes now. That is several GB, only this one time.")
    try:
        if subprocess.run(["ollama", "pull", MODEL]).returncode:
            stop("The model did not arrive.", f"update Ollama, check the internet and the free space, then type: ollama pull {MODEL}")
    except FileNotFoundError:
        stop("The command ollama was not found.", "open a new terminal, or start the computer again.")
print(f"  [x] The AI model {MODEL} is here")
try:
    import tkinter  # noqa: F401
    print("  [x] The practice chat and the practice phone")
except ImportError:
    print("  [ ] The practice chat and the practice phone needs tkinter.\n      DO THIS (Linux): sudo apt install python3-tk")
print("\n  All ready. Now make the empty file my_bot.py in this folder.\n")
