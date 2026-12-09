"""ข้อ 17 — as 8519 item 14 (read as 99 5/6): n = 199, m = 133, n − m = 66."""

from fractions import Fraction

from otk.sheets.mwit8519_math.q14 import check, solve  # noqa: F401

PARAMS = {"means": (Fraction(599, 6),)}
ANSWER = (66,)
VARIANTS = [{"means": (Fraction(7, 2),)}, {"means": (Fraction(59, 6),)}, {"means": (Fraction(46, 3),)}]
