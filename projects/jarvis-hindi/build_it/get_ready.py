"""Run this once:  python get_ready.py
It downloads the two models, says one sentence, and shows whether the microphone and Ollama work."""
import mouth
import ears
import ollama

mouth.say("नमस्ते! अब आप कुछ बोलिए।")
print("You said:", ears.listen())
try:
    names = [m.model for m in ollama.list().models]
    print("AI model:", "ready" if any(n.startswith("gemma3:4b") for n in names) else "missing. Run:  ollama pull gemma3:4b")
except Exception:
    print("AI model: Ollama is not running. Start it from the Start menu, then run this file again.")
