"""ข้อ 24 — the same exam as posn2561_math item 24 (another scan, with handwritten solutions); solved there."""

from otk.sheets.posn2561_math.q24 import check, solve  # noqa: F401

PARAMS = {'ab': 8, 'cd': 5, 'bp': 6, 'angle': 60}
ANSWER = 43
VARIANTS = [{'ab': 6, 'cd': 4, 'bp': 4, 'angle': 45}, {'ab': 8, 'cd': 5, 'bp': 6, 'angle': 90}, {'ab': 10, 'cd': 3, 'bp': 2, 'angle': 30}, {'ab': 5, 'cd': 5, 'bp': 5, 'angle': 60}, {'ab': 8, 'cd': 5, 'bp': 6, 'angle': 20}, {'ab': 8, 'cd': 5, 'bp': 6, 'angle': 0}]
TOL = 1e-06
