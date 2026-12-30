"""ข้อ 30 — With n = ⌊x⌋ and f = {x}: f² − 10nf + n² = 0, f = n(5 − 2√6) < 1 for n ≤ 9, so x = 54 − 18√6 = 54 − √1944.

``check`` bisects for f in each block and recovers a and b; c is the 12."""
from math import floor, isqrt, sqrt

PARAMS = {'c': 12}
ANSWER = 1998
VARIANTS = [{'c': 8}]


def solve(c=12):
    h = (c - 2) // 2                                   # f = n(h − √(h² − 1))
    n = floor(1 / (h - sqrt(h * h - 1)))
    return n * (h + 1) + n * n * (h * h - 1)


def check(c=12):
    best = None
    for n in range(1, 60):
        def g(f, n=n):
            return (n + f) ** 2 - c * n * f
        if g(1.0) >= 0:                                # no root below 1 any more
            break
        lo, hi = 0.0, 1.0
        for _ in range(100):
            f = (lo + hi) / 2
            lo, hi = (f, hi) if g(f) > 0 else (lo, f)
        best = n + lo
    found = [a + round((a - best) ** 2) for a in range(1, 400)
             if a > best and abs((a - best) ** 2 - round((a - best) ** 2)) < 1e-9 and isqrt(round((a - best) ** 2)) ** 2 != round((a - best) ** 2)]
    assert len(found) == 1
    return found[0]
