"""The step files and the three helpers, without AI and without internet."""
import subprocess
import sys
from pathlib import Path

import pytest

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import check_me  # noqa: E402

STEPS = sorted((HERE / "steps").glob("step*.py"))


@pytest.fixture
def kit():
    for m in ("brain", "hands", "proof"):
        sys.modules.pop(m, None)
    import brain
    import hands
    hands.pages["Octopus"] = check_me.FACTS["Octopus"]
    return brain, hands


@pytest.mark.parametrize("n,right", [(1, 0), (2, 2), (3, 3), (4, 3), (5, 5), (6, 6), (7, 7)])
def test_steps(n, right):
    f = STEPS[n - 1]
    assert sum(bool(r) for _, r, _ in check_me.results(check_me.run(f), check_me.run(f, never=True))) == right


def test_endless_loop_is_found(tmp_path):
    f = tmp_path / "my_agent.py"
    f.write_text(STEPS[4].read_text(encoding="utf-8").replace("for turn in range(15):", "while True:"), encoding="utf-8")
    assert check_me.run(f, never=True)["endless"]


def test_check_me_names_the_line(tmp_path):
    (tmp_path / "my_agent.py").write_text("from brain import think\nprint(think([1])\n", encoding="utf-8")
    r = subprocess.run([sys.executable, HERE / "check_me.py", "my_agent.py"], cwd=tmp_path, capture_output=True, text=True)
    assert "cannot read line" in r.stdout and r.returncode == 1


def test_the_list_becomes_a_talk(kit):
    brain, _ = kit
    m = brain.messages(["Why?", brain.Step("search", {"query": "octopus"}), "Pages: Octopus"], "RULES")
    assert [x["role"] for x in m] == ["system", "user", "assistant", "tool"] and m[3]["tool_name"] == "search"


def test_notes_are_real_sentences(kit):
    brain, hands = kit
    S = brain.Step
    assert "Kept 2" in hands.use(S("note", {"page": "octopus", "lines": "1, 2, 99"}))
    assert [n.text for n in hands.notes] == check_me.FACTS["Octopus"]
    assert "already" in hands.use(S("note", {"page": "octopus", "lines": "1, 2, 99"}))
    assert "Not yet" in hands.use(S("finish", {})) and "not read" in hands.use(S("note", {"page": "Cat", "lines": "1"}))
    assert "missing" in hands.use(S("read", {})) and "Use one of your tools" in hands.use(S("nothing", {}))


def test_own_tool_gives_notes(kit, monkeypatch):
    brain, hands = kit
    monkeypatch.chdir(HERE)
    opened = []
    monkeypatch.setattr(hands.webbrowser, "open", opened.append)

    def my_notes(word):
        """Look into my own notes."""
        return open("my_notes.txt", encoding="utf-8").read()
    hands.add(my_notes)
    assert hands.TOOLS[0]["function"]["name"] == "my_notes" and "1: Our teacher" in hands.use(brain.Step("my_notes", {"word": "octopus"}))
    hands.use(brain.Step("note", {"page": "my_notes", "lines": "1"}))
    hands.show("1")
    hands.show("7")
    hands.show("")
    assert not opened and hands.notes[0].page == "my_notes"


def test_link_marks_the_sentence(kit):
    _, hands = kit
    a = hands.link(hands.Note("It is a well-known animal, and it lives in the deep sea.", "Blue-ringed octopus"))
    assert a == "https://en.wikipedia.org/wiki/Blue-ringed_octopus#:~:text=It%20is%20a%20well%2Dknown%20animal%2C,in%20the%20deep%20sea."


def test_red_pen(kit):
    _, hands = kit
    import proof
    notes = [hands.Note(t, "Octopus") for t in check_me.FACTS["Octopus"]]
    got = proof.check("The skin has small bags of colour [2]. Octopuses read the newspaper [1]. It has 9 arms and is soft [1]. The octopus is soft.", notes)
    assert [ok for ok, _ in got] == [True, False, False, False]
    f = proof.fits
    assert f("It weighs 1000 kg", "It weighs 1,000 kg.") and not f("It has 5 hearts", "It has 15 hearts.")
    assert not f("An octopus never lives in an ocean", "An octopus lives in every ocean.") and f("It can not fly", "The animal can't fly.") and not f("They are.", "They are.")


def test_short_sentence_is_marked_whole(kit):
    _, hands = kit
    assert hands.link(hands.Note("Cats purr when they are happy.", "Cat")).endswith("text=Cats%20purr%20when%20they%20are%20happy.")


@pytest.mark.parametrize("body,right", [('return open("my_notes.txt", encoding="utf-8").read()', True), ('return "\\n".join(x for x in open("my_notes.txt", encoding="utf-8") if word in x)', True), ('return "my teacher"', False)])
def test_the_challenge_has_many_answers(tmp_path, body, right):
    f = tmp_path / "my_agent.py"
    f.write_text(STEPS[6].read_text(encoding="utf-8").replace('return open("my_notes.txt", encoding="utf-8").read()', body), encoding="utf-8")
    assert check_me.run(f)["own_read"] == right


def test_busy_wikipedia(kit, monkeypatch):
    _, hands = kit
    answers = iter([{"error": {"code": "busy"}}, {"query": {"search": [{"title": "Octopus"}]}}])

    class Answer:
        def __init__(self, *a, **k): self.body = next(answers)
        def raise_for_status(self): pass
        def json(self): return self.body
    monkeypatch.setattr(hands.time, "sleep", lambda s: None)
    monkeypatch.setattr(hands.requests, "get", Answer)
    assert "Octopus" in hands.search("octopus")


def test_a_page_without_a_note_is_named(kit):
    brain, hands = kit
    hands.numbered("Octopus", [0, 1])
    assert "page Octopus" in hands.use(brain.Step("finish", {})) and "page Octopus" in hands.use(brain.Step("nothing", {}))
    hands.use(brain.Step("note", {"page": "Octopus", "lines": "1"}))
    assert "another word" in hands.use(brain.Step("finish", {"x": "1"}))
