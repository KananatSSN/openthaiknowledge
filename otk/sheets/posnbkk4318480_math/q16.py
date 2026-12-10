"""ข้อ 16 — the same exam as posn2561_math item 16 (another scan, with handwritten solutions); solved there."""

from fractions import Fraction

from otk.sheets.posn2561_math.q16 import check, solve  # noqa: F401

PARAMS = {'a': 2, 'ra': 5, 'b': -3, 'rb': -7}
ANSWER = (Fraction(12, 5), Fraction(1, 5))
VARIANTS = [{'a': 1, 'ra': 3, 'b': 4, 'rb': 9}, {'a': -1, 'ra': 0, 'b': 5, 'rb': 12}, {'a': 2, 'ra': 7, 'b': -3, 'rb': 7}, {'a': 3, 'ra': -2, 'b': -2, 'rb': 8}, {'a': 0, 'ra': 1, 'b': 6, 'rb': -5}, {'a': 2, 'ra': 5, 'b': 2, 'rb': 5}]
