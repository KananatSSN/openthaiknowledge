"""ข้อ 17 — x = (2y + 1)/(y − 5) at y = a + 1 is (2a + 3)/(a − 4).

``check`` sends each option back through f."""
from fractions import Fraction as F

PARAMS = {'c': 1}                               # f(x) = (5x + c)/(x − 2)
ANSWER = '3'
VARIANTS = [{'c': -1}, {'c': -3}]


def solve(c=1):
    return {1: '1', -1: '2', 3: '3', -3: '4'}.get(2 + c, 'ไม่มี')


def check(c=1):
    out = []
    for i, k in enumerate((1, -1, 3, -3), 1):
        xs = [(F(2 * a + k, a - 4), a) for a in (-7, 0, 1, 9, 12)]
        if all(x != 2 and (5 * x + c) / (x - 2) == a + 1 for x, a in xs):
            out.append(str(i))
    return ', '.join(out) or 'ไม่มี'
