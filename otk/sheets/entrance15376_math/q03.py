"""ข้อ 3 — the shared c² is 9 + 7 = 16; (6, 0) gives a² = 36, and b² = a² − c².

``check`` adds the distances from (6, 0) to the foci and reads b at the top point."""
from math import hypot, sqrt

PARAMS = {'p': 9, 'q': 7, 'x': 6}
ANSWER = 56
VARIANTS = [{'x': 5}, {'q': 16, 'x': 7}]


def solve(p=9, q=7, x=6):
    return 2 * x * x - (p + q)


def check(p=9, q=7, x=6):
    c = sqrt(p + q)
    total = abs(x - c) + abs(x + c)
    lo, hi = 0.0, 100.0
    for _ in range(100):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if 2 * hypot(c, mid) < total else (lo, mid)
    return (total / 2) ** 2 + lo * lo
