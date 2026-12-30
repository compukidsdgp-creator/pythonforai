"""Run this once:  python get_ready.py
It downloads the two models, says one sentence, and shows whether the microphone and Ollama work."""
import mouth
import ears
import face
import ollama

mouth.say("नमस्ते! अब आप कुछ बोलिए।")
face.show("You", ears.listen())
try:
    names = [m.model for m in ollama.list().models]
    ready = any(n.startswith("gemma4:e2b") for n in names)
    face.show("Jarvis", "सब तैयार है।" if ready else "AI model is missing. Run:  ollama pull gemma4:e2b")
    if ready:
        mouth.say("सब तैयार है।")
except Exception:
    face.show("Jarvis", "Ollama is not running. Start it from the Start menu, then run this file again.")
    input("Press Enter to end")
