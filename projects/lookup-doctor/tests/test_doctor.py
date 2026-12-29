import sys
from pathlib import Path

import pytest
from openpyxl import Workbook, load_workbook

sys.path.insert(0, str(Path(__file__).parents[1]))
import doctor
import make_workbook


def one(text):
    (call, args), = doctor.calls(text)
    return doctor.check("S!A1", call, args)


def test_counting_columns_is_a_risk_and_both_new_formulas_point_to_the_right_columns():
    f = one("=VLOOKUP(A2,Prices!$A$2:$E$13,5,FALSE)")
    assert len(f.problems) == 1 and "5 columns" in f.problems[0]
    assert f.index_match == "=INDEX(Prices!$E$2:$E$13,MATCH(A2,Prices!$A$2:$A$13,0))"
    assert f.xlookup == '=XLOOKUP(A2,Prices!$A$2:$A$13,Prices!$E$2:$E$13,"Not found")'


@pytest.mark.parametrize("end, risky", [("", True), (",TRUE", True), (",1", True), (",true", True), (",FALSE", False), (",0", False), (",", False)])
def test_missing_or_true_fourth_part(end, risky):
    f = one(f"=VLOOKUP(A2,$A$2:$E$13,5{end})")
    assert any("near" in p or "slabs" in p for p in f.problems) == risky


def test_table_that_does_not_start_in_column_a_and_sheet_name_with_space_and_apostrophe():
    f = one("=VLOOKUP(B7,'Rahul''s list'!C:H,3,0)")
    assert f.index_match == "=INDEX('Rahul''s list'!$E:$E,MATCH(B7,'Rahul''s list'!$C:$C,0))"


def test_inside_iferror_the_error_must_stay_an_error(tmp_path):
    w = Workbook()
    w.active["A1"] = "=IFERROR(VLOOKUP(B1,D:F,3,FALSE),0)"
    w.save(tmp_path / "a.xlsx")
    (f,), *_ = doctor.examine(tmp_path / "a.xlsx")
    assert f.xlookup == "=XLOOKUP(B1,$D:$D,$F:$F)" and "inside" in f.note


def test_stars_need_a_2_in_xlookup():
    assert one('=VLOOKUP("*"&A2&"*",$A$2:$C$9,3,FALSE)').xlookup == '=XLOOKUP("*"&A2&"*",$A$2:$A$9,$C$2:$C$9,"Not found",2)'


def test_slabs_keep_the_near_match():
    f = one("=VLOOKUP(B2,$A$2:$B$5,2,TRUE)")
    assert f.slabs == ["=INDEX($B$2:$B$5,MATCH(B2,$A$2:$A$5,1))", '=XLOOKUP(B2,$A$2:$A$5,$B$2:$B$5,"Not found",-1)']


def test_table_written_from_right_to_left():
    assert one("=VLOOKUP(A2,$E$2:$A$13,5,0)").index_match == "=INDEX($E$2:$E$13,MATCH(A2,$A$2:$A$13,0))"


@pytest.mark.parametrize("number, risky", [("1+1", True), ("{2,3}", True), ("COLUMN(C1)", False), ("COLUMNS($A:C)", False)])
def test_column_number_that_is_not_a_plain_number(number, risky):
    assert bool(one(f"=VLOOKUP(A2,$A:$E,{number},FALSE)")) == risky


@pytest.mark.parametrize("last, words", [("2", "slabs"), ("-1", "slabs"), ("H1", "Make sure")])
def test_other_values_in_the_fourth_part(last, words):
    assert words in one(f"=VLOOKUP(A2,$A:$E,5,{last})").problems[0]


def test_inside_other_functions_with_commas_and_brackets_in_text():
    got = doctor.calls('=IFERROR(VLOOKUP(TRIM(A2)&"a,b)",T!A:C,2,0),VLOOKUP(LEFT(B2,3),T!A:C,3))')
    assert [a[1] for a in got] == [['TRIM(A2)&"a,b)"', "T!A:C", "2", "0"], ["LEFT(B2,3)", "T!A:C", "3"]]


def test_a_vlookup_inside_a_vlookup_is_found_too():
    assert len(doctor.calls("=VLOOKUP(VLOOKUP(A1,X!A:B,2,0),Y!A:C,3,0)")) == 2


def test_text_that_only_says_vlookup_is_not_a_formula_call():
    assert doctor.calls('="Use VLOOKUP(a,b) here"') == [] and doctor.calls("=MYVLOOKUP(A1,B:C,2)") == []


def test_number_found_with_match_is_safe_with_false():
    assert one("=VLOOKUP(A2,$A:$E,MATCH(\"Price\",$1:$1,0),FALSE)") is None


def test_table_with_a_name_gets_a_note_and_no_invented_formula():
    f = one("=VLOOKUP(A2,PriceList,3,FALSE)")
    assert f.problems and not f.xlookup and "yourself" in f.note


def test_asking_for_more_columns_than_the_table_has():
    f = one("=VLOOKUP(A2,$A:$C,5,FALSE)")
    assert "error" in f.problems[0] and not f.xlookup


def test_first_column_only_is_not_a_risk():
    assert one("=VLOOKUP(A2,$A:$C,1,FALSE)") is None


def test_the_whole_practice_file(tmp_path, capsys):
    path = make_workbook.build(tmp_path / "p.xlsx")
    before = Path(path).read_bytes()
    found, total, new = doctor.examine(path)
    assert (total, new) == (32, 11) and len(found) == 32
    assert doctor.main([str(path)]) == 0
    text = capsys.readouterr().out
    assert "VLOOKUPs in this file: 32" in text and "2016 and 2019" in text
    assert Path(path).read_bytes() == before


def test_the_suggested_formulas_are_the_ones_in_the_practice_bill(tmp_path):
    path = make_workbook.build(tmp_path / "p.xlsx")
    bill = load_workbook(path)["Bill"]
    f = [x for x in doctor.examine(path)[0] if x.where == "Bill!C2"][0]
    assert f.index_match == bill["D2"].value and f.xlookup == bill["E2"].value.replace("_xlfn.", "")


def test_a_file_without_vlookup(tmp_path):
    w = Workbook()
    w.active["A1"] = "=SUM(1,2)"
    w.save(tmp_path / "a.xlsx")
    assert doctor.report(*doctor.examine(tmp_path / "a.xlsx")) == "VLOOKUPs in this file: 0. At risk: 0."


def test_plain_messages_for_wrong_files(tmp_path, capsys):
    bad = tmp_path / "b.xlsx"
    bad.write_text("not excel")
    old = tmp_path / "old.xls"
    old.write_text("x")
    assert [doctor.main(a) for a in ([], ["no.xlsx"], [str(bad)], [str(old)])] == [2, 1, 1, 1]
    out = capsys.readouterr().out
    assert "cannot find" in out and "Traceback" not in out
