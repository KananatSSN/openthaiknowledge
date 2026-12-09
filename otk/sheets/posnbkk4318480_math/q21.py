"""ข้อ 21 — the same exam as posn2561_math item 21 (another scan, with handwritten solutions); solved there."""

from fractions import Fraction  # noqa: F401

from otk.sheets.posn2561_math.q21 import check, solve  # noqa: F401

PARAMS = {'height_scale': Fraction(3, 2), 'radius_scale': Fraction(3, 4)}
ANSWER = 64
VARIANTS = [{'height_scale': Fraction(2, 1), 'radius_scale': Fraction(1, 2)}, {'height_scale': Fraction(4, 3), 'radius_scale': Fraction(4, 5)}, {'height_scale': Fraction(5, 4), 'radius_scale': Fraction(2, 3)}, {'height_scale': Fraction(3, 1), 'radius_scale': Fraction(1, 4)}, {'height_scale': Fraction(1, 2), 'radius_scale': Fraction(3, 2)}, {'height_scale': Fraction(3, 2), 'radius_scale': Fraction(1, 1)}]
TOL = 1e-06
