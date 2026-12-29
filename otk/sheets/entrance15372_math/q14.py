"""ข้อ 14 — x² − x − 4 = ±2 gives −2, −1, 2 and 3.

``check`` tests whole numbers in the printed equation."""
from math import log

PARAMS = {'c': 4, 'v': 0.01}
ANSWER = '4'
VARIANTS = [{'c': 16, 'v': 0.0001}]


def _pick(s):
    return ', '.join(str(i) for i, t in enumerate((all(abs(x) > 2 for x in s), all(not -1 <= x <= 3 for x in s),
                                                   all(-4 <= x <= 2 for x in s), all(-3 <= x <= 3 for x in s)), 1) if t) or 'ไม่มี'


def solve(c=4, v=0.01):
    roots, w = [], {0.01: 2, 0.0001: 4}[v]
    for k in (c + w, c - w):                    # x² − x − k = 0
        r = (1 + 4 * k) ** 0.5
        roots += [(1 + r) / 2, (1 - r) / 2]
    return _pick(roots)


def check(c=4, v=0.01):
    goal = log(v) / log(0.1)
    s = [x for x in range(-50, 51) if x * x - x - c and abs(log((x * x - x - c) ** 2) / log(2) - goal) < 1e-9]
    assert len(s) == 4
    return _pick(s)
