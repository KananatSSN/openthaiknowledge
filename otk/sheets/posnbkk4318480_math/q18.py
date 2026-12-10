"""ข้อ 18 — the same exam as posn2561_math item 18 (another scan, with handwritten solutions); solved there."""

from fractions import Fraction

from otk.sheets.posn2561_math.q18 import check, solve  # noqa: F401

PARAMS = {'m': 2, 'k': 1}
ANSWER = Fraction(13, 30)
VARIANTS = [{'m': 1, 'k': 1}, {'m': 3, 'k': 1}, {'m': 1, 'k': 3}, {'m': 3, 'k': 2}, {'m': 5, 'k': 4}, {'m': 7, 'k': 2}]
