"""ข้อ 29 — the same exam as posn2561_math item 29 (another scan, with handwritten solutions); solved there."""

from fractions import Fraction

from otk.sheets.posn2561_math.q29 import check, solve  # noqa: F401

PARAMS = {'faces': 6, 'thresholds': (2, 3, 4)}
ANSWER = Fraction(8, 9)
VARIANTS = [{'thresholds': (2, 3)}, {'thresholds': (3, 4, 5)}, {'faces': 8, 'thresholds': (2, 3, 4)}, {'faces': 6, 'thresholds': (4,)}, {'faces': 6, 'thresholds': (5, 5, 5, 5)}, {'faces': 4, 'thresholds': (1, 2, 3)}, {'faces': 6, 'thresholds': (6, 6)}]
