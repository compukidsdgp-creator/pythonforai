"""Is everything ready?   python get_ready.py"""
import subprocess
import sys


def stop(problem, repair):
    print(f"\n  [ ] {problem}\n      DO THIS: {repair}\n")
    sys.exit(1)


print("\n  Getting your research agent ready\n")
if sys.version_info < (3, 9):
    stop(f"Python {sys.version.split()[0]} is too old.", "install Python 3.12 from python.org.")
print(f"  [x] Python {sys.version.split()[0]}")
try:
    import requests
except ImportError:
    stop("The package requests is missing.", "python -m pip install -r requirements.txt")
from brain import MODEL, OLLAMA  # noqa: E402

HOME = OLLAMA.split("/api")[0]
try:
    have = [m["name"] for m in requests.get(HOME + "/api/tags", timeout=10).json()["models"]]
except requests.RequestException:
    stop("Ollama does not answer. It is the program that runs the free AI model.", "install it from ollama.com, start it once, then run this file again.")
print("  [x] Ollama is running")
if MODEL not in have:
    print(f"  ... The AI model {MODEL} comes now, about 7 GB, only this one time.")
    try:
        if subprocess.run(["ollama", "pull", MODEL]).returncode:
            stop("The model did not arrive.", f"update Ollama, check the internet and the free space, then type: ollama pull {MODEL}")
    except FileNotFoundError:
        stop("The command ollama was not found.", "open a new terminal, or start the computer again.")
print(f"  [x] The AI model {MODEL} is here")
import hands  # noqa: E402

try:
    found = hands.search("octopus")
except requests.RequestException:
    found = ""
if "Octopus" not in found:
    stop("Wikipedia does not answer.", "check the internet, then run this file again.")
print("  [x] Wikipedia answers")
print("\n  All ready. Now make the empty file my_agent.py in this folder.\n")
