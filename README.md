# Python for AI — channel studio

Everything that makes the **Python for AI** YouTube channel (@pythonforaidotin): the video engine, the locked style, brand files,
the project ideas pool, and the code of every project shown in a video. Kept separate from the CBSEMock repo.

| Folder | What is in it |
|---|---|
| `STYLE_GUIDE.md` | The locked video standard (25 Dec 2026). Read it before making a video. |
| `studio/` | Video engine: `make_tpl.py` + `scenes_v2.py` (scenes), `render.py` (frames → MP4, music, sound effects), `engine.js`, `clips.py`, fonts, brand assets, specs, voice clips |
| `projects/` | The tested code of each video's project (first: `person-alert`) |
| `brand/` | Logo (SVG + PNG, dark/light), profile picture, YouTube banner, Facebook cover |
| `plan/` | Project pool additions from the two idea catalogues (JSON) |
| `tools/` | Voice scripts: `make_voice.py <id>` dispatches the voice workflows and waits |
| `.github/workflows/` | `voice.yml` (Rohit, Indic Parler), `voice-fetch.yml` (saves clips), `myvoice.yml` (owner's cloned voice, IndicF5) |

## Make a video
1. Build and test the project in `projects/<name>/`.
2. Write `studio/specs/<id>.json` (scenes, Hinglish lines, sound effects, SEO).
3. `python3 tools/make_voice.py <id>` — voices only new lines.
4. `cd studio && python3 make_tpl.py && python3 render.py <id> --preview 5,20,40` → look at the stills.
5. `python3 render.py <id> --out <id>.mp4`.

## Secrets this repo needs (Settings → Secrets and variables → Actions)
- `HF_TOKEN` — Hugging Face token (the same one the CBSEMock repo uses)
- `LONGVID_VOICE_KEY` — the key that decrypts the owner's reference recordings in `studio/myvoice/` (same value as in CBSEMock)
