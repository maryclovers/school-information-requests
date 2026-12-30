import csv
import json
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

import pytest

ROOT = Path(__file__).parent.parent
sys.path.insert(0, str(ROOT))
from deadlines import CLOCKS, educational_record, freedom_of_information, subject_access
from redact import make_pdf

REGISTER = list(csv.DictReader(open(ROOT / "register.csv")))
MUST_NOT_APPEAR = json.loads((ROOT / "must_not_appear.json").read_text())


@pytest.mark.parametrize("received, due", [
    (date(2027, 1, 31), date(2027, 3, 1)),    # there is no 31 February, and the 28th is a Sunday
    (date(2026, 11, 25), date(2026, 12, 29)),  # Christmas Day, then a weekend, then a bank holiday
    (date(2026, 7, 20), date(2026, 8, 20)),   # summer holidays do not stop this clock
    (date(2026, 12, 10), date(2027, 1, 11)),  # 10 January is a Sunday
])
def test_one_calendar_month(received, due):
    assert subject_access(received) == due


def test_waiting_for_id_moves_the_date():
    assert (subject_access(date(2026, 11, 3), 6) - subject_access(date(2026, 11, 3))).days == 6


def test_half_term_does_not_count_for_the_school_record():
    assert educational_record(date(2026, 9, 7)) == date(2026, 9, 28)   # three clear weeks
    assert educational_record(date(2026, 10, 12)) == date(2026, 11, 9)  # the same three weeks with half term in them


def test_freedom_of_information_stops_at_60_working_days():
    # over the summer 20 school days could take months, so the 60 working day limit is there to catch it
    assert freedom_of_information(date(2026, 9, 7)) == date(2026, 10, 5)
    import deadlines
    terms, deadlines.TERMS = deadlines.TERMS, [(date(2027, 1, 4), date(2027, 2, 12))]
    try:
        assert freedom_of_information(date(2026, 9, 7)) == date(2026, 11, 30)
    finally:
        deadlines.TERMS = terms


@pytest.mark.parametrize("row", REGISTER, ids=lambda r: r["number"])
def test_every_answer_was_in_time(row):
    received = date.fromisoformat(row["received"])
    due = CLOCKS[row["kind"]](received, *([int(row["days_paused"])] if row["kind"] == "subject access" else []))
    assert due == date.fromisoformat(row["last_day"]) and received <= date.fromisoformat(row["answered"]) <= due


@pytest.mark.parametrize("case", MUST_NOT_APPEAR)
def test_nothing_private_is_left_in_the_pdf(case, tmp_path):
    folder = ROOT / "requests" / case
    fresh = tmp_path / "redacted.pdf"
    make_pdf(folder / "original.txt", fresh)
    for pdf in (folder / "redacted.pdf", fresh):
        text = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, text=True, check=True).stdout
        assert "Year" in text  # the rest of the page is still there
        for word in MUST_NOT_APPEAR[case]:
            assert word not in text, word


@pytest.mark.parametrize("case", MUST_NOT_APPEAR)
def test_the_reply_does_not_name_them_either(case):
    reply = (ROOT / "requests" / case / "reply.md").read_text()
    assert not [w for w in MUST_NOT_APPEAR[case] if w in reply]


def test_the_boxes_give_nothing_away():
    original = (ROOT / "requests/01-a-phone-call-about-a-fall/original.txt").read_text()
    from redact import BOX, redact
    assert redact(original).count(BOX) == len(re.findall(r"\[\[", original)) == 3


@pytest.mark.parametrize("folder", sorted((ROOT / "requests").iterdir()), ids=lambda f: f.name[:2])
def test_every_decision_links_to_a_rule(folder):
    assert re.search(r"\(https://(ico\.org\.uk|www\.gov\.uk|www\.legislation\.gov\.uk)/", (folder / "case.md").read_text())
