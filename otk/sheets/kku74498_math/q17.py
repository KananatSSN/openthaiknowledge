"""ข้อ 17 — y = x² + 6x + 13 = (x + 3)² + 4: the lowest point is (−3, 4) and the least value 4.

The answer is the lowest point (its y is the least value). The kku30593_math solver with b = 6, c = 13."""

from otk.sheets.kku30593_math.q08 import check, solve  # noqa: F401

PARAMS = {'b': 6, 'c': 13}
ANSWER = (-3, 4)
VARIANTS = [{'b': -4}, {'c': -1}, {'b': -10, 'c': 30}]
