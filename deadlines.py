"""works out the last day a school can answer, for each kind of request.

the three clocks run differently, and mixing them up is the easiest way to be late.
the rules come from the ICO and gov.uk. the links are in README.md.
"""
import calendar
from datetime import date, timedelta

BANK_HOLIDAYS = {date(2026, 8, 31), date(2026, 12, 25), date(2026, 12, 28), date(2027, 1, 1), date(2027, 3, 26), date(2027, 3, 29)}
# when the pupils are in. this is the made-up school's calendar, so a real school has to put in its own
TERMS = [(date(2026, 9, 3), date(2026, 10, 23)), (date(2026, 11, 2), date(2026, 12, 18)), (date(2027, 1, 4), date(2027, 2, 12)), (date(2027, 2, 22), date(2027, 3, 25))]


def is_working_day(day):
    return day.weekday() < 5 and day not in BANK_HOLIDAYS


def is_school_day(day):
    return is_working_day(day) and any(start <= day <= end for start, end in TERMS)


def count_on(day, how_many, counts):
    """the day after it arrives is day 1."""
    while how_many:
        day += timedelta(days=1)
        how_many -= counts(day)
    return day


def subject_access(received, days_paused=0):
    """one calendar month, holidays included. it only moves for a weekend or a bank holiday at the end.

    the clock stops while the school waits for proof of who somebody is.
    """
    year, month = (received.year, received.month + 1) if received.month < 12 else (received.year + 1, 1)
    due = date(year, month, min(received.day, calendar.monthrange(year, month)[1])) + timedelta(days=days_paused)
    while not is_working_day(due):
        due += timedelta(days=1)
    return due


def educational_record(received):
    """a parent's own right to the school record. 15 school days, and only at a school the council maintains."""
    return count_on(received, 15, is_school_day)


def freedom_of_information(received):
    """20 school days or 60 working days, whichever comes first."""
    return min(count_on(received, 20, is_school_day), count_on(received, 60, is_working_day))


CLOCKS = {"subject access": subject_access, "educational record": educational_record, "freedom of information": freedom_of_information}
