"""Run this once:  python get_ready.py
It looks at everything your Jarvis needs, one after the other, and says what to do if something is missing."""
import importlib
import shutil
import subprocess
import sys

MODEL = "gemma4:e2b"


def stop(problem, repair):
    print(f"\n  STOP: {problem}\n  DO THIS: {repair}\n  Then run this file again.\n")
    if sys.stdin.isatty():
        input("Press Enter to end")
    sys.exit(1)


def ok(text):
    print("  OK  ", text, flush=True)


def python_version():
    v = sys.version_info
    if not (3, 10) <= v[:2] <= (3, 13):
        stop(f"This is Python {v[0]}.{v[1]}.", "Install Python 3.12 from python.org and tick 'Add python.exe to PATH'.")
    ok(f"Python {v[0]}.{v[1]}")


def packages():
    for name in ("numpy", "requests", "ollama", "faster_whisper", "kokoro_onnx", "sounddevice"):
        try:
            importlib.import_module(name)
        except ModuleNotFoundError:
            stop(f"The package {name} is missing.", f'"{sys.executable}" -m pip install -r requirements.txt')
        except ImportError as e:                               # a DLL is missing on Windows
            stop(f"The package {name} does not start: {e}", "On Windows install the 'Microsoft Visual C++ Redistributable' (x64) from microsoft.com and restart the computer.")
        except OSError:                                        # sounddevice on Linux
            stop("The sound library PortAudio is missing.", "On Linux: sudo apt install libportaudio2")
        except Exception as e:                                 # sounddevice finds no sound system at all
            stop(f"The package {name} does not start: {e}", "Restart the computer. If it stays, plug in a headset and try again.")
    ok("All packages are here")


def ai_model():
    import ollama
    if not shutil.which("ollama"):
        stop("Ollama is not installed.", "Get it from ollama.com/download, install it, and open a new terminal.")
    try:
        names = [m.model for m in ollama.list().models]
    except Exception:
        stop("Ollama is not running.", "Open the Ollama app from the Start menu (Mac: Applications, Linux: ollama serve).")
    if not any(n.startswith(MODEL) for n in names):
        print(f"  The AI model {MODEL} is not here yet. Downloading about 4.6 GB. You can have some tea.")
        if subprocess.run(["ollama", "pull", MODEL]).returncode:
            stop("The download did not finish.", f"Check the internet and the free space, then: ollama pull {MODEL}")
    ok(f"The AI model {MODEL}")


def voice_and_microphone():
    import sounddevice as sd
    try:
        sd.query_devices(kind="input"), sd.query_devices(kind="output")
    except (sd.PortAudioError, ValueError):
        stop("No microphone or no speaker was found.", "Plug one in. On Windows also: Settings, Privacy, Microphone, allow desktop apps.")
    print("  Voice and ears: the first time about 600 MB are downloaded")
    import ears
    import face
    import mouth
    ok("Voice and ears")
    mouth.say("नमस्ते! अब आप कुछ बोलिए।")
    face.show("You", ears.listen())
    ok("Your microphone")
    face.show("Jarvis", "सब तैयार है।")
    mouth.say("सब तैयार है।")


if __name__ == "__main__":
    print("\nIs everything ready for your Jarvis?")
    python_version()
    packages()
    ai_model()
    voice_and_microphone()
    print("\n  All is ready. Make the file my_jarvis.py and start.\n")
