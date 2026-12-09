"""ข้อ 14 — the 8519 solver with means = (Fraction(599, 6),) (this copy's reading); answer (66,)."""

from fractions import Fraction  # noqa: F401

from otk.sheets.mwit8519_math.q14 import check, solve  # noqa: F401

PARAMS = {'means': (Fraction(599, 6),)}
ANSWER = (66,)
VARIANTS = [{'means': (Fraction(7, 2), Fraction(15, 2))}, {'means': (Fraction(35, 4), Fraction(57, 2))}, {'means': (Fraction(46, 3), Fraction(49, 3))}]
