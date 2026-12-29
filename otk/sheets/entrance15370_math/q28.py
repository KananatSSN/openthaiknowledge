"""ข้อ 28 — (1) 60% are at 40 or below; (2) the mean of the classes is 38.9 and √481.44/38.9 = 0.56.

``check`` counts the 500 pupils at the middle of their class."""
from math import sqrt

PARAMS = {'share': (20, 40, 24, 10, 6), 'var': 481.44}
ANSWER = 'ไม่มี'
VARIANTS = [{'share': (20, 30, 34, 10, 6)}, {'share': (20, 40, 24, 10, 6), 'var': 378.3025}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(share=(20, 40, 24, 10, 6), var=481.44):
    mean = sum(p * (10.5 + 20 * i) for i, p in enumerate(share)) / 100
    return _label(sum(share[2:]) == 50, abs(sqrt(var) / mean - 0.5) < 1e-9)


def check(share=(20, 40, 24, 10, 6), var=481.44):
    marks = [10.5 + 20 * i for i, p in enumerate(share) for _ in range(5 * p)]
    return _label(2 * sum(m > 40 for m in marks) == 500, abs(4 * var - (sum(marks) / 500) ** 2) < 1e-6)
