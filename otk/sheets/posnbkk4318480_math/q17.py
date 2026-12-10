"""ข้อ 17 — the same exam as posn2561_math item 17 (another scan, with handwritten solutions); solved there."""

from fractions import Fraction

from otk.sheets.posn2561_math.q17 import check, solve  # noqa: F401

PARAMS = {'leg_a': 4, 'leg_b': 3}
ANSWER = Fraction(64, 25)
VARIANTS = [{'leg_a': 8, 'leg_b': 6}, {'leg_a': 5, 'leg_b': 12}, {'leg_a': 12, 'leg_b': 5}, {'leg_a': 8, 'leg_b': 15}, {'leg_a': 1, 'leg_b': 1}, {'leg_a': 7, 'leg_b': 24}]
TOL = 1e-07
