"""ข้อ 18 — 2, a, b, c, d in order with mean 7, median 8 and mode 10: b = 8, c = d = 10, a = 5. With 1, e, e + 2, 7, e + 5 (mean 7, e = 20/3)
and x, y, z added, the mode is 5 and the smallest value occurs twice: x, y, z are 5, 5, 1, so xyz = 25.

The answer is xyz. ``solve`` adds the 5s the mode needs and a second copy of the smallest value; ``check`` tries every x ≤ y ≤ z in
−10…20.
"""

from collections import Counter
from fractions import Fraction

PARAMS = {"mean": 7, "median": 8, "mode": 10, "newmode": 5}
ANSWER = 25
VARIANTS = [{"newmode": 7}, {"mean": 8, "newmode": 3}, {"median": 9, "mean": 8, "newmode": 9}]


def _base(mean, median, mode):
    a = 5 * mean - 2 - median - 2 * mode
    e = Fraction(5 * 7 - 1 - 7 - 2 - 5, 3)
    return [2, a, median, mode, mode, 1, e, e + 2, 7, e + 5]


def _ok(data, newmode):
    c = Counter(data)
    top = max(c.values())
    lo = min(data)
    return [v for v, n in c.items() if n == top] == [newmode] and c[lo] == 2


def solve(mean=7, median=8, mode=10, newmode=5):
    base = _base(mean, median, mode)
    c = Counter(base)
    need = max(n for v, n in c.items() if v != newmode) + 1 - c[newmode]
    if need > 3 or need < 0:
        return None
    rest = 3 - need
    lo = min(base + [newmode])
    if rest == 1 and Counter(base + [newmode] * need)[lo] == 1 and lo != newmode:
        out = newmode ** need * lo
    elif rest == 0 and Counter(base + [newmode] * need)[lo] == 2:
        out = newmode ** need
    else:
        return None
    return int(out) if _ok(base + [newmode] * need + [lo] * rest, newmode) else None


def check(mean=7, median=8, mode=10, newmode=5):
    base = _base(mean, median, mode)
    R = range(-10, 21)
    hits = {x * y * z for x in R for y in R if y >= x for z in R if z >= y and _ok(base + [x, y, z], newmode)}
    return hits.pop() if len(hits) == 1 else None
