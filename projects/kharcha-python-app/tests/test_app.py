"""Every step with the real Streamlit, and the check with every step."""
import sys
from pathlib import Path

import pytest
from streamlit.testing.v1 import AppTest

HERE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(HERE))
import check_me  # noqa: E402

STEPS = {p.stem.split("_")[0]: p for p in (HERE / "steps").glob("*.py")}


def add(app, what, amount):
    if app.text_input:
        app.text_input[0].set_value(what)
    app.number_input[0].set_value(amount)
    app.button[0].click().run()
    assert not app.exception
    return app.metric[0].value


@pytest.mark.parametrize("step,totals", [("step2", ["40", "25"]), ("step3", ["40", "65"]), ("step4", ["40", "65"]), ("step5", ["40", "65"]), ("step6", ["40", "65"])])
def test_real_streamlit(step, totals):
    """Step 2 forgets for real: Streamlit runs the whole file again after every press."""
    app = AppTest.from_file(str(STEPS[step]), default_timeout=20).run()
    assert not app.exception and [add(app, "Tea", 40), add(app, "Bus", 25)] == totals


def test_limit_and_undo():
    app = AppTest.from_file(str(STEPS["step6"]), default_timeout=20).run()
    app.button[1].click().run()
    assert not app.exception and app.metric[0].value == "0"
    assert not app.error
    add(app, "Shoes", 1500)
    assert app.error[0].value == "Over your limit!"
    app.button[1].click().run()
    assert app.metric[0].value == "0" and not app.error


@pytest.mark.parametrize("step,right", [("step1", 0), ("step2", 2), ("step3", 3), ("step4", 5), ("step5", 6), ("step6", 7)])
def test_check(step, right):
    text = check_me.report(STEPS[step].read_text(encoding="utf-8"))
    assert f"{right} of 7" in text, text


def test_check_reads_rupees_and_attributes():
    code = STEPS["step6"].read_text(encoding="utf-8").replace('st.metric("Total", total)', 'st.metric("Total", f"Rs {total:,}")').replace('st.session_state["items"]', "st.session_state.items_").replace('"items" not in', '"items_" not in')
    assert "7 of 7" in check_me.report(code)


def test_check_names_the_error():
    assert "cannot read line 2" in check_me.report('import streamlit as st\nst.title("a"\n')
    assert "NameError" in check_me.report("import streamlit as st\nst.title(name)\n")


def test_the_page_and_the_folder_have_the_same_check():
    page = HERE.parents[1] / "website/pad/check_me.py"
    if page.exists():
        assert page.read_text(encoding="utf-8") == (HERE / "check_me.py").read_text(encoding="utf-8")


def test_app_is_step_5():
    assert (HERE / "app.py").read_text(encoding="utf-8") == STEPS["step5"].read_text(encoding="utf-8")
