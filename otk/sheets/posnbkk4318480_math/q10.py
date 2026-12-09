"""ข้อ 10 — the same exam as posn2561_math item 10 (another scan, with handwritten solutions); solved there."""

from otk.sheets.posn2561_math.q10 import check, solve  # noqa: F401

PARAMS = {'k': 3, 'c': 7, 't': 3}
ANSWER = 2
VARIANTS = [{'k': 1, 'c': 2, 't': 2}, {'k': 2, 'c': 10, 't': 11}, {'k': 3, 'c': 7, 't': -3}, {'k': 1, 'c': 5, 't': 9}, {'k': 3, 'c': 7, 't': 100}, {'k': 0, 'c': 7, 't': 3}]
TOL = 1e-07
