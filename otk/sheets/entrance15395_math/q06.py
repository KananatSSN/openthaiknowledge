"""ข้อ 6 — √(1 − x²) takes [−1, 1] onto [0, 1], and 10 to that power covers [1, 10].

``check`` tests which numbers are inputs and outputs."""
from math import log

PARAMS = {'b': 10}
ANSWER = '3'
VARIANTS = [{'b': 100}]


def solve(b=10):
    return '3' if b == 10 else 'ไม่มี'


def check(b=10):
    G = [k / 4 for k in range(-20, 481)]
    D = [x for x in G if 1 - x * x >= 0]
    R = [y for y in G if y > 0 and -1e-12 <= log(y) / log(b) <= 1 + 1e-12]
    opts = (((-1, 1), (0, 1)), ((0, 1), (1, 10)), ((-1, 1), (1, 10)))
    ok = [str(i) for i, ((p, q), (u, v)) in enumerate(opts, 1)
          if D == [x for x in G if p <= x <= q] and R == [y for y in G if u <= y <= v]]
    return ', '.join(ok) or 'ไม่มี'
