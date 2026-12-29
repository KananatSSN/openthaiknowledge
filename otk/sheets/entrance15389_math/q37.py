"""ข้อ 37 — s² is 50 and 250, the means 15 and 40: 7.1/15 against 15.8/40.

``check`` uses the statistics module."""
from statistics import mean, pstdev

PARAMS = {'b': (15, 30, 45, 60, 50)}
ANSWER = '(1), (2)'
VARIANTS = [{'b': (15, 30, 45, 60, 75)}, {'b': (6, 11, 16, 21, 26)}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(b=(15, 30, 45, 60, 50)):
    n, t = 5, sum(b)
    v = sum(x * x for x in b) * n - t * t       # 25 times the variance; 1250 for A
    return _label(v > 1250, v * 75 ** 2 < 1250 * t ** 2)


def check(b=(15, 30, 45, 60, 50)):
    a = (5, 10, 15, 20, 25)
    return _label(pstdev(b) - pstdev(a) > 1e-9, pstdev(a) / mean(a) - pstdev(b) / mean(b) > 1e-9)
