"""ข้อ 21 — both sides tend to ¼, but f(1) = 1.

``check`` compares values close to 1."""
from math import sqrt

PARAMS = {'at': 1}
ANSWER = '(1)'
VARIANTS = [{'at': 0.25}]


def _label(*truth):
    return ', '.join(n for n, t in zip(('(1)', '(2)'), truth) if t) or 'ไม่มี'


def solve(at=1):
    return _label(True, at == 0.25)


def check(at=1):
    e = 1e-6
    left, right = 1 / (3 * (1 - e) + 1), (2 - sqrt(5 - (1 + e))) / e
    return _label(abs(left - right) < 1e-4, max(abs(left - at), abs(right - at)) < 1e-4)
