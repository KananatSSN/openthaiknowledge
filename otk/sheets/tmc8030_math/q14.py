"""ข้อ 14 — x² + x is above −1, so 3(x² + x + 2) = 15 and x = (−1 + √13)/2: −1 + 13 + 2 = 14.

``check`` finds the largest solution by bisection and the numbers by search; s is the 15."""
from math import gcd, sqrt

PARAMS = {'s': 15}
ANSWER = 14
VARIANTS = [{'s': 21}]


def solve(s=15):
    return -1 + 1 + 4 * (s // 3 - 2) + 2


def check(s=15):
    lo, hi = 0.0, 100.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if abs(x * x + x + 1) + abs(x * x + x + 2) + abs(x * x + x + 3) < s else (lo, x)
    found = [a + b + c for c in range(1, 4) for a in range(-9, 10) for b in (round((c * lo - a) ** 2),)
             if gcd(a, c) == 1 and c * lo > a and abs(sqrt(b) - c * lo + a) < 1e-9]
    assert len(found) == 1
    return found[0]
