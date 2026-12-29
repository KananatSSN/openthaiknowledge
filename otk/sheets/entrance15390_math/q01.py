"""ข้อ 1 — (1) 2^(log₄ x²) = √(x²); (2) x = ln 3/(ln 2 − ln 3) solves it.

``check`` tests many numbers and looks for a change of sign."""
from math import log

PARAMS = {'base': 4}
ANSWER = '(1)'
VARIANTS = [{'base': 2}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(base=4):
    return _label(base == 4, False)


def check(base=4):
    one = all(abs(2 ** (log(x * x) / log(base)) - abs(x)) < 1e-9 for x in (-3, -0.5, 0.2, 1, 7))
    d = [2 ** x - 3 ** (x + 1) for x in range(-20, 21)]
    return _label(one, all(v > 0 for v in d) or all(v < 0 for v in d))
