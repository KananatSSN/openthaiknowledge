"""ข้อ 6 — as MWIT 2567 round 1 (8353), solved there: a truck bed 1.25 × 2 × 0.4 wa = 1 cubic wa = 8 m³ (1 wa = 2 m); 27 kwian = 54 m³ needs 54/8 = 6.75, so 7 trucks (option 3)."""

from fractions import Fraction  # noqa: F401

from otk.sheets.mwit8353_math.q06 import check, solve  # noqa: F401

PARAMS = {'dims': (Fraction(5, 4), Fraction(2, 1), Fraction(2, 5)), 'kwian': 27}
ANSWER = 7
VARIANTS = [{'kwian': 16}, {'kwian': 100}, {'dims': (Fraction(1, 1), Fraction(2, 1), Fraction(1, 2))}]
