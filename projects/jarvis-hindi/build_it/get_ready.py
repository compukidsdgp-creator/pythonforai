"""Run this once:  python get_ready.py
It downloads the two models, says one sentence, and shows whether the microphone and Ollama work."""
import mouth
import ears
import face
import ollama

try:
    mouth.say("नमस्ते! अब आप कुछ बोलिए।")
    face.show("You", ears.listen())
except ears.sd.PortAudioError:
    print("No microphone or speaker was found. Plug one in, allow it in the settings, and run this file again.")
    raise SystemExit
try:
    ready = any(m.model.startswith("gemma4:e2b") for m in ollama.list().models)
    problem = "The AI model is missing. Run:  ollama pull gemma4:e2b"
except Exception:
    ready, problem = False, "Ollama is not running. Start it, then run this file again."
if ready:
    face.show("Jarvis", "सब तैयार है।")
    mouth.say("सब तैयार है।")
else:
    print(problem)
    face.show("Jarvis", problem)
    input("Press Enter to end")
