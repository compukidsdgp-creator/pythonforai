import sys
from pathlib import Path
import pytest, requests
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import agent, tools
from check import check, sentences

EYE = "Octopuses have only one type of light cell in their eyes, so they are probably colour-blind and see the world in grey."
SKIN = "The skin of an octopus has thousands of small colour bags. Muscles pull these bags open in less than 1 second."


@pytest.fixture(autouse=True)
def web(monkeypatch):
    """A tiny Wikipedia with two pages."""
    tools.pages.clear(); tools.notes.clear()
    text = {"Octopus": EYE + "\n" + "Unrelated words about cooking and markets in many countries of the world, again and again.", "Skin": SKIN}
    def ask(**what):
        if "srsearch" in what: return {"search": [{"title": "Octopus", "snippet": "An <span>octopus</span> &amp; more"}] if "octopus" in what["srsearch"] else []}
        t = what["titles"].capitalize(); return {"pages": [{"title": t, "extract": text[t]}] if t in text else [{"title": t, "missing": True}]}
    monkeypatch.setattr(tools, "ask", ask)


def test_search(): assert tools.search("octopus") == "- Octopus: An octopus & more" and "simpler" in tools.search("xyz")


def test_read_keeps_what_fits_the_question():
    out = tools.read("octopus", "Are octopuses colour-blind?", room=150); assert "one type of light cell" in out and "cooking" not in out and "Octopus" in tools.pages
    assert "There is no page" in tools.read("Moon cheese", "x")


def test_note_needs_a_page_that_was_read():
    assert "not read" in tools.note("They are clever.", "Octopus"); tools.read("Octopus", "eyes"); assert "cannot find" in tools.note("They dance at night with friends.", "Octopus") and tools.note("One light cell.", "Octopus") == "Note 1 is saved." and "already" in tools.note("One light cell.", "Octopus") and len(tools.notes) == 1


def test_check():
    out = check("Octopuses have one type of light cell [1]. Muscles open the bags in less than 1 second. [2] They live for 90 years [1]. They fly to the moon every winter [2]. Nobody has seen it yet. This is a strange claim [7].", [EYE, SKIN])
    assert [o[0] for o in out] == [True, True, False, False, False, False] and "number 90" in out[2][2] and out[4][2] == "no source" and "does not exist" in out[5][2]


def test_words_must_stand_close_together():
    """The real mistake from our first run: every word was somewhere on the long page, but the claim was not."""
    page = "Arms can touch and taste the food. " + "It lives in many seas and eats crabs at night. " * 5 + "Some cells reflect light. " + "The eggs hatch after some months in a cave. " * 5 + "Its sight is good. The surroundings are matched by colour."
    s = "They match their surroundings through touch and light reflection rather than sight [1]."; assert not check(s, [page])[0][0] and check("The arms touch and taste food [1].", [page])[0][0]


def test_sentences_keep_their_source(): assert sentences("They see grey light only. [1] The skin has small bags [1][2].") == ["They see grey light only [1].", "The skin has small bags [1][2]."]


def say(name=None, text="", **args): return {"role": "assistant", "content": text, "tool_calls": [{"function": {"name": name, "arguments": args}}] if name else []}


def test_the_whole_way(monkeypatch, tmp_path, capsys):
    script = [say("search", query="octopus"), say("search", query="octopus"), say("read", title="Octopus"), say("finish"), say(text="I think I know it."), say("read", title="Skin"), say("fly"), say("note", fact="No page given"),
              *[say("note", fact=f"One type of light cell in their eyes, {i}", page="Octopus") for i in range(4)], say("note", fact="Muscles pull bags open in 1 second", page="Skin"), say("finish"), say(text="Octopuses have one type of light cell [1].\nMuscles open the bags [2].")]
    heard = []
    def think(messages, with_tools=True): heard.append([dict(m) for m in messages]); return script[len(heard) - 1]
    monkeypatch.setattr(agent, "think", think); monkeypatch.setattr(agent, "STEPS", 20); monkeypatch.chdir(tmp_path)
    r = agent.main("Are octopuses colour-blind?"); told = [m["content"] for m in heard[-2] if m["role"] == "tool"]
    assert "did this already" in told[1] and "Not yet. You have 0 notes" in told[3] and "no tool fly" in told[5] and "missing" in told[6]
    assert len(heard[-1]) == 2 and "[2] Muscles pull" in heard[-1][1]["content"] and r["sources"] == ["Octopus", "Skin"] and all(ok for ok, *_ in r["check"])
    f = next((tmp_path / "reports").glob("*.md")).read_text(encoding="utf-8"); assert "CC BY-SA" in f and "wiki/Octopus" in f and "2 of 2 sentences" in capsys.readouterr().out


def test_it_stops(monkeypatch):
    n = []; monkeypatch.setattr(agent, "think", lambda m, t=True: n.append(1) or say("search", query="octopus")); assert agent.research("x", show=lambda *_: 0) == [] and len(n) == agent.STEPS


def test_no_internet(monkeypatch):
    def broken(**_): raise requests.ConnectionError()
    monkeypatch.setattr(tools, "ask", broken); assert "did not answer: ConnectionError" in agent.do("search", {"query": "octopus"}, "x", set())
