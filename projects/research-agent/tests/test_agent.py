import sys
from pathlib import Path
import pytest, requests
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import agent, tools
from check import check, sentences

EYE = "Octopuses have only one type of light cell in their eyes, so they are probably colour-blind."
FOOD = "The market opens at six in the morning and sells fresh bread to everybody."
SKIN = "The skin of an octopus has thousands of small colour bags. Muscles pull these bags open in less than 1 second."


@pytest.fixture(autouse=True)
def web(monkeypatch):
    """A tiny Wikipedia with two pages."""
    tools.pages.clear(); tools.notes.clear()
    text = {"Octopus": f"{FOOD} {FOOD}\n== Eyes ==\n{EYE} {FOOD} {FOOD}", "Skin": SKIN}
    def ask(**what):
        if "srsearch" in what: return {"search": [{"title": "Octopus", "snippet": "An <span>octopus</span> &amp; more"}] if "octopus" in what["srsearch"] else []}
        t = what["titles"].capitalize(); return {"pages": [{"title": t, "extract": text[t]}] if t in text else [{"title": t, "missing": True}]}
    monkeypatch.setattr(tools, "ask", ask)


def test_search(): assert tools.search("octopus") == "- Octopus (An octopus & more)" and "simpler" in tools.search("xyz")


def test_read_numbers_the_sentences_that_fit():
    out = tools.read("octopus", "color blind eyes", room=100); assert out == f"PAGE Octopus\n3: {EYE}" and len(tools.pages["Octopus"]) == 5
    assert "There is no page" in tools.read("Moon cheese", "x") and "says nothing about" in tools.read("Skin", "volcano")


def test_cut_does_not_stop_at_a_short_form(): assert len(tools.cut("The species O. vulgaris has skin that can see light, e.g. Blue light in the deep sea. " + EYE)) == 2 and "described by Dr. Smith in his long book" in tools.cut("The octopus was first described by Dr. Smith in his long book about the sea.")[0]


def test_a_note_is_a_real_quote():
    assert "not read" in tools.note("Octopus", "3"); tools.read("Octopus", "eyes")
    assert "3 is saved. There is no sentence 99. You have 1 notes" in tools.note("Octopus", "3, 99") and tools.notes == [{"quote": EYE, "page": "Octopus", "line": 3}]
    assert "already" in tools.note("Octopus", [3]) and "Give the numbers" in tools.note("Octopus", "all") and len(tools.notes) == 1
    assert "Only 4 at a time" in tools.note("Octopus", "1 2 3 4 5") and len(tools.notes) == 4


def test_check():
    a, b = tools.cut(SKIN)
    out = check("Octopuses have one type of light cell [1]. Muscles open the color bags in less than 1 second. [3] They live for 90 years [1]. They hide perfectly even in the dark [2]. Nobody has seen it yet. The skin has small bags that muscles pull [2, 3].", [EYE, a, b])
    assert [o[0] for o in out] == [True, True, False, False, False, True] and out[5][1].endswith("pull [2][3].") and out[4][1] == "Nobody has seen it yet."


def test_a_wrong_or_missing_number_is_repaired():
    a, b = tools.cut(SKIN); assert [o[1] for o in check("Muscles pull the bags open, [1]. Octopuses have one type of light cell. The skin has thousands of small bags [9].", [EYE, a, b])] == ["Muscles pull the bags open [3].", "Octopuses have one type of light cell [1].", "The skin has thousands of small bags [2]."]


def test_two_quotes_do_not_make_one_proof(): assert check("Tea cures cold feet [1][2].", ["Tea is green, my friend.", "Cold rain falls down."])[0][0] is False and check("Muscles pull the bags [1]", ["Muscles pull bags."])[0][1] == "Muscles pull the bags [1]."


@pytest.mark.parametrize("args", [None, "x", [], {}, {"title": None, "look_for": None}, {"page": ["Octopus"], "lines": [1]}, {"query": 5}])
def test_nonsense_from_the_model(monkeypatch, args):
    for name in ("search", "read", "note", None):
        monkeypatch.setattr(agent, "think", lambda m, t=True: {"role": "assistant", "content": None, "tool_calls": [{"function": {"name": name, "arguments": args}}]}); assert agent.research("x", show=lambda *_: 0) == []
    assert agent.write("x", []) == ""


def test_sentences_keep_their_source(): assert sentences("They see grey light only. [1] The skin has small bags [1][2].") == ["They see grey light only [1].", "The skin has small bags [1][2]."]


def say(name=None, text="", **args): return {"role": "assistant", "content": text, "tool_calls": [{"function": {"name": name, "arguments": args}}] if name else []}


def test_the_whole_way(monkeypatch, tmp_path, capsys):
    script = [say("search", query="octopus"), say("search", query="octopus"), say("read", title="Octopus", look_for="eyes light"), say("finish"), say(text="I think I know it."), say("read", title="Skin", look_for="bags"), say("fly"), say("note", page="Skin"),
              say("note", page="Skin", lines="1, 2"), say("note", page="Octopus", lines="3 4 5"), say("finish"), say(text="Muscles pull the bags open [2]. They hide in the dark [1]."), say(text="They have one type of light cell [3]. It is magic [1].")]
    heard = []
    def think(messages, with_tools=True): heard.append([dict(m) for m in messages]); return script[len(heard) - 1]
    monkeypatch.setattr(agent, "think", think); monkeypatch.setattr(agent, "STEPS", 20); monkeypatch.chdir(tmp_path)
    r = agent.main("Are octopuses colour-blind?"); told = [m["content"] for m in heard[-3] if m["role"] == "tool"]
    assert "did this already" in told[1] and "Not yet. You have 0 notes" in told[3] and "no tool fly" in told[5] and "missing" in told[6]
    assert len(heard[-1]) == 2 and f"[3] {EYE}" in heard[-1][1]["content"] and "They hide in the dark" in heard[-1][1]["content"] and len(r["good"]) == 2 and len(r["out"]) == 1
    f = next((tmp_path / "reports").glob("*.md")).read_text(encoding="utf-8"); shown = capsys.readouterr().out
    assert "CC BY-SA" in f and "wiki/Octopus" in f and "magic" not in f and "Taken out: It is magic" in shown and "2 sentence(s), each with its quote. 1 taken out" in shown


def test_it_stops(monkeypatch):
    n = []; monkeypatch.setattr(agent, "think", lambda m, t=True: n.append(1) or say("search", query="octopus")); assert agent.research("x", show=lambda *_: 0) == [] and len(n) == agent.STEPS


def test_the_new_tool_from_the_readme(monkeypatch, tmp_path):
    code = (Path(__file__).resolve().parents[1] / "README.md").read_text(encoding="utf-8").split("```python")[1].split("```")[0]; exec(code, tools.__dict__)
    (tmp_path / "my notes").mkdir(); (tmp_path / "my notes" / "sea.txt").write_text("On Monday we saw a small octopus near the old harbour wall. It was as brown as the stones.", encoding="utf-8"); monkeypatch.chdir(tmp_path)
    assert tools.my_notes("Octopus").startswith("PAGE sea.txt\n1: On Monday") and "saved" in tools.note("sea.txt", "1") and tools.my_notes("volcano") == "Nothing found." and agent.link("sea.txt") == "" and "wiki/Mimic_octopus" in agent.link("Mimic octopus")
    del tools.my_notes


def test_no_internet(monkeypatch):
    def broken(**_): raise requests.ConnectionError()
    monkeypatch.setattr(tools, "ask", broken); assert "did not answer: ConnectionError" in agent.do("search", {"query": "octopus"}, (seen := set())) and not seen
