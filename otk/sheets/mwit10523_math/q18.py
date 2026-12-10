"""ข้อ 18 — 2, a, b, c, d (mean 7, median 8, mode 10) gives 2, 5, 8, 10, 10; 1, e, e + 2, 7, e + 4 with mean 7 gives e = 7. With x, y, z added the
mode is 5 and the smallest value occurs twice: two more 5s and a second 1, xyz = 25.

The answer is xyz. ``solve`` adds the 5s the mode needs and a copy of the least value; ``check`` tries every x ≤ y ≤ z in −10…30.
"""

from collections import Counter
from fractions import Fraction

PARAMS = {"offs": (2, 4), "newmode": 5}
ANSWER = 25
VARIANTS = [{"offs": (2, 5)}, {"newmode": 8}, {"offs": (1, 3), "newmode": 9}]


def _base(offs):
    e = Fraction(35 - 1 - 7 - offs[0] - offs[1], 3)
    return [2, 5, 8, 10, 10, 1, 7, e, e + offs[0], e + offs[1]]


def _ok(data, newmode):
    c = Counter(data)
    top = max(c.values())
    return [v for v, n in c.items() if n == top] == [newmode] and c[min(data)] == 2


def solve(offs=(2, 4), newmode=5):
    base = _base(offs)
    c = Counter(base)
    need = max(n for v, n in c.items() if v != newmode) + 1 - c[newmode]
    if not 0 <= need <= 3:
        return None
    filled = base + [newmode] * need
    lo = min(filled)
    rest = 3 - need
    extra = [lo] * rest if Counter(filled)[lo] + rest == 2 else None
    if extra is None or not _ok(filled + extra, newmode):
        return None
    out = Fraction(newmode) ** need * Fraction(lo) ** rest
    return int(out) if out.denominator == 1 else float(out)


def check(offs=(2, 4), newmode=5):
    base = _base(offs)
    R = range(-10, 31)
    hits = {x * y * z for x in R for y in R if y >= x for z in R if z >= y and _ok(base + [x, y, z], newmode)}
    return hits.pop() if len(hits) == 1 else None
