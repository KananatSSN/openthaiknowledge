"""ข้อ 71 — The centres are 5 apart and 1 apart in height, so √24 across; adding the radius 2: 2√6 + 2.

``check`` slides the small circle until it touches the big one."""
import math

PARAMS = {'big': 3, 'small': 2}
ANSWER = 2 * math.sqrt(6) + 2
VARIANTS = [{'small': 1}, {'big': 9, 'small': 4}, {'big': 5, 'small': 5}]


def solve(big=3, small=2):
    return 2 * math.sqrt(big * small) + small


def check(big=3, small=2):
    lo, hi = 0.0, 100.0
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if math.dist((0, big), (x, small)) < big + small else (lo, x)
    return x + small
