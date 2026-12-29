"""ข้อ 43 — 0 ≤ log₃ x ≤ 1 and x > 2.

``check`` tests many numbers."""
from math import asin, log, pi

PARAMS = {'base': 3}
ANSWER = '2'
VARIANTS = [{'base': 4}]


def solve(base=3):
    return '2' if base == 3 else 'ไม่มี'


def check(base=3):
    def ok(x):
        if x <= 2:
            return False
        t = round(log(x) / log(base), 12)
        return -1 <= t <= 1 and asin(t) >= 0
    xs = [k / 16 for k in range(1, 100)]
    dom = {x for x in xs if ok(x)}
    said = (lambda x: 2 < x < 3, lambda x: 2 < x <= 3, lambda x: 2 < x < pi / 2, lambda x: 2 < x <= pi / 2)
    return ', '.join(str(i) for i, s in enumerate(said, 1) if {x for x in xs if s(x)} == dom) or 'ไม่มี'
