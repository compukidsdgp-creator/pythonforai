import copy
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).parent))
import check as C

LONG = "x" * 200
GOOD = {"scenes": [{"id": i, "say": [LONG]} for i in ("hook", "live", "setup", "flow", "wrong", "limits", "own", "outro")],
        "practical": {"problem": "A small shop loses enquiries that come in at night.", "learn": "The student can build and explain the four steps.", "your_own": "Change the name, the goods and the reply in client.toml.",
                      "workflow": [["Save", "first, so that nothing is lost"], ["Reply", "at once, the customer is waiting"], ["Sort", "later, because the AI is slow"]],
                      "roles": {"see_it": ["live"], "setup": ["setup"], "workflow": ["flow"], "mistake": ["wrong"], "limits": ["limits"], "your_own": ["own"]},
                      "wins": [["live", "it works, seen with own eyes"], ["setup", "the board is on my computer"], ["wrong", "I can repair a mistake"], ["own", "it carries my own name"]],
                      "loop": ["hook", "wrong", "Is the AI always right?"], "recap": "own", "setup": ["python a.py"], "screens": "none: this video has no program with a window, only a terminal"}}


def test_good():
    assert C.problems(GOOD, "<span>python</span> a.py", "python a.py") == []


@pytest.mark.parametrize("change,word", [
    (lambda s: s.pop("practical"), "no block"), (lambda s: s["practical"].update(problem="sales"), "problem"), (lambda s: s["practical"]["workflow"].pop(), "workflow"),
    (lambda s: s["practical"]["roles"].pop("mistake"), "mistake"), (lambda s: s["practical"]["roles"].update(see_it=["nothing"]), "does not exist"), (lambda s: s["practical"]["roles"].update(see_it=["own"]), "running program"),
    (lambda s: s["practical"]["wins"].pop(), "wins"), (lambda s: s["practical"].update(wins=[["live", "it works, seen with own eyes"]] * 4), "without a reward"), (lambda s: s["practical"].update(loop=["hook", "live", "x"]), "loop"), (lambda s: s["practical"].pop("recap"), "recap"),
    (lambda s: s["practical"].update(screens="nowhere"), "no pictures"), (lambda s: s["practical"].update(setup=["ollama pull x"]), "not on the screen"), (lambda s: s["scenes"].extend({"id": f"t{i}", "say": [LONG]} for i in range(6)), "doing")])
def test_bad(change, word):
    s = copy.deepcopy(GOOD)
    change(s)
    assert any(word in x for x in C.problems(s, "<span>python</span> a.py", "python a.py"))


def test_every_finished_video_since_the_rule():
    assert {v: C.check(v) for v in C.due() if C.check(v)} == {}


def flow_spec(**f):
    s = [{"id": i, "say": ["x" * 400]} for i in ("hook", "one", "flow", "two", "three", "four", "run", "end")]
    return {"scenes": s, "practical": {"flow": {"map": "flow", "run": "run", "here": ["two", "three", "four"], **f}}}


def test_flow():
    from check import flow
    page = "".join(f'<section class="scene" data-scene="{i}"><i data-live="{k}"></i></section>' for i, k in (("flow", "flowmap"), ("run", "flowrun"), ("two", "flowhere"), ("three", "flowhere"), ("four", "flowhere")))
    assert flow(flow_spec(), page) == []
    assert flow(flow_spec(here=["two"]), page) and flow({**flow_spec(), "practical": {}}, page)
    assert "second half" in flow(flow_spec(run="one"), page)[0]
    assert flow(flow_spec(), page.replace("flowrun", "other")) == ["flow: the scene run has no flowrun"]
