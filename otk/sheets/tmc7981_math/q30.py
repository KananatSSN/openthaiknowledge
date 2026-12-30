"""ข้อ 30 — With n = ⌊x⌋ and f = {x}: (n + f)² = 10nf gives f = n(4 − √15) < 1, so n ≤ 7 and k = 35 − 7√15 = 35 − √735: 770.

``check`` solves for f by bisection for every n and tests the form of k; c is the 10."""
from math import sqrt

PARAMS = {'c': 10}
ANSWER = 770
VARIANTS = [{'c': 8}]


def solve(c=10):
    # f = n(h − √(h² − 1)) with h = (c − 2)/2
    h = (c - 2) // 2
    n = next(n for n in range(100, 0, -1) if n * (h - sqrt(h * h - 1)) < 1)
    return n * (h + 1) + n * n * (h * h - 1)


def check(c=10):
    best = 0.0
    for n in range(1, 60):
        lo, hi = 1e-9, 1.0                                  # (n + f)² − c·n·f falls on (0, 1)
        if (n + 1) ** 2 >= c * n:
            continue
        for _ in range(100):
            f = (lo + hi) / 2
            lo, hi = (f, hi) if (n + f) ** 2 > c * n * f else (lo, f)
        best = max(best, n + lo)
    found = [(a, round((a - best) ** 2)) for a in range(1, 60) if a > best and abs(sqrt(round((a - best) ** 2)) - (a - best)) < 1e-10]
    assert len(found) == 1
    return sum(found[0])
