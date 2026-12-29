"""ข้อ 1 — f runs from 0 to 2, so 0 (x = ±3), 1 (two x) and 2 (x = 0) are hit: five numbers.

``check`` counts sign changes and end points of f − v."""
from math import sqrt

PARAMS = {'values': (0, 1, 2, 3)}
ANSWER = 5
VARIANTS = [{'values': (0, 1)}, {'values': (0.5, 1, 1.5, 2)}]


def solve(values=(0, 1, 2, 3)):
    # 9v² = 36 − 4x², so x² = 9 − 9v²/4
    return sum(1 if v == 2 else 2 if 0 <= v < 2 else 0 for v in values)


def check(values=(0, 1, 2, 3)):
    found = set()
    for v in values:
        for i in range(-3000, 3001):
            x = i / 1000
            if abs(sqrt(36 - 4 * x * x) / 3 - v) < 1e-12:
                found.add(x)
        for sign in (1, -1):
            lo, hi = 0.0, 3.0
            if 0 < v < 2:
                for _ in range(100):
                    x = (lo + hi) / 2
                    lo, hi = (x, hi) if sqrt(36 - 4 * x * x) / 3 > v else (lo, x)
                found.add(sign * lo)
    return len({round(x, 6) for x in found})
