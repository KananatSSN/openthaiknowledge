"""ข้อ 2 — U = [−1, 3]: x = 3 breaks 1, x = −1 breaks 2, √3 < 2 breaks 4; any x < 0 gives 3.

``check`` tests eighths."""
from math import sqrt

PARAMS = {'r': 2}                               # |x − 1| ≤ r
ANSWER = '3'
VARIANTS = [{'r': 1.5}]


def solve(r=2):
    lo, hi = 1 - r, 1 + r
    t = (hi < 3 and lo > -3, lo > -1 and hi < 3, lo < 0, hi > 4)
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)


def check(r=2):
    U = [k / 8 for k in range(-80, 81) if abs(k / 8 - 1) <= r]
    t = (all(x * x - 3 < 6 for x in U), all(1 < x + 2 < 5 for x in U),
         any(abs(x + 2) < 2 - x for x in U), any(x >= 0 and sqrt(x) > 2 for x in U))
    return ', '.join(str(i) for i, v in enumerate(t, 1) if v)
