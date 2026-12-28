"""Ears: record until you stop talking, then turn the speech into Hindi text on this laptop."""
import numpy as np

RATE = 16000
BLOCK = 1600                    # 0.1 second
SILENCE = 1.0                   # stop after this many quiet seconds
MODEL = "small"                 # tiny and base write Hindi badly, medium is better but slower
WORDS = "जार्विस, अभी समय क्या हुआ है? मौसम, तारीख़, टाइम। नोट करो। यूट्यूब, गूगल, गिटहब खोलो।"     # words it should expect
_model = None


def is_loud(block, room):
    """Louder than the room's own noise?"""
    return float(np.sqrt(np.mean(block ** 2))) > max(room * 3, 0.01)


def cut(blocks, room, silence=SILENCE):
    """The blocks of one sentence: from the first loud block until the quiet part after it."""
    said, quiet = [], 0
    for b in blocks:
        loud = is_loud(b, room)
        if not said and not loud:
            continue
        said.append(b)
        quiet = 0 if loud else quiet + 1
        if quiet >= silence * RATE / BLOCK or len(said) >= 15 * RATE / BLOCK:
            break
    return np.concatenate(said) if said else np.zeros(0, np.float32)


def record():
    import sounddevice as sd
    with sd.InputStream(samplerate=RATE, channels=1, dtype="float32", blocksize=BLOCK) as mic:
        def blocks():
            while True:
                yield mic.read(BLOCK)[0][:, 0].copy()
        b = blocks()
        room = min(0.02, float(np.median([np.sqrt(np.mean(next(b) ** 2)) for _ in range(5)])))
        return cut(b, room)


def to_text(sound, language="hi"):
    """sound: numbers from the microphone, 16,000 a second."""
    global _model
    if _model is None:
        from faster_whisper import WhisperModel
        try:                                        # already downloaded: no internet needed
            _model = WhisperModel(MODEL, device="cpu", compute_type="int8", local_files_only=True)
        except Exception:
            print("Downloading the hearing model (only the first time) …")
            _model = WhisperModel(MODEL, device="cpu", compute_type="int8")
    parts, _ = _model.transcribe(sound, language=language, initial_prompt=WORDS,
                                 condition_on_previous_text=False, vad_filter=True)
    return " ".join(p.text.strip() for p in parts).strip()
