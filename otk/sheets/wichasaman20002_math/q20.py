"""ข้อ 20 — f(y) = 9 only for y = 3/2 (y + 3 = 9 gives 6, not < 1); f(c) = 3/2 gives c = −3/2 (4c² = 3/2 has no root ≥ 1).
c = −3/2 lies in (−2, −1).

The answer is the option interval (lo, hi) holding c. ``solve`` inverts each branch; ``check`` bisects
f(f(c)) − 9 on a scan."""

import math
from fractions import Fraction

OPTIONS = ((-2, -1), (-1, 0), (0, 1), (1, 2), (2, 3))
PARAMS = {'k': 3, 'm': 4, 'target': 9}
ANSWER = (-2, -1)
VARIANTS = [{'target': 25}, {'target': Fraction(1024, 25)}, {'k': 4, 'm': 9, 'target': Fraction(729, 4)}]


def _f(x, k, m):
    return x + k if x < 1 else m * x * x


def _pick(c):
    hits = [o for o in OPTIONS if o[0] < c < o[1]]
    return hits[0] if len(hits) == 1 else None


def _preimages(y, k, m):
    out = []
    if y - k < 1:
        out.append(y - k)
    if y / m >= 1:
        out.append(math.sqrt(y / m))
    return out


def solve(k=3, m=4, target=9):
    cs = [c for y in _preimages(Fraction(target), k, m) for c in _preimages(y, k, m)]
    return _pick(cs[0]) if len(cs) == 1 else None


def check(k=3, m=4, target=9):
    g = lambda c: _f(_f(c, k, m), k, m) - float(target)
    roots, x, step = [], -20.0, 0.001
    while x < 20:
        if g(x) * g(x + step) < 0:                    # a sign change: a root, or a jump of f
            lo, hi = x, x + step
            for _ in range(60):
                mid = (lo + hi) / 2
                lo, hi = (lo, mid) if g(lo) * g(mid) <= 0 else (mid, hi)
            if abs(g(lo)) < 1e-6:
                roots.append(lo)
        x += step
    return _pick(roots[0]) if len(roots) == 1 else None
