"""ข้อ 19 — A is the branch round 8 + 6i with a = 4 and c = 5, so |z| takes all values from 9: k ≤ 2567/9, 285 numbers.

``d`` and ``n`` are the 8 and 2567. ``check`` turns z round each circle."""
import cmath
import math

PARAMS = {'d': 8, 'n': 2567}
ANSWER = 285
VARIANTS = [{'d': 6}, {'d': 4, 'n': 1000}, {'d': 2, 'n': 99}]


def solve(d, n):
    return 2 * n // (10 + d)


def check(d, n):
    focus = 8 + 6j
    start = cmath.phase(focus)
    count = 0
    for k in range(1, n + 1):
        r = n / k
        # the difference changes without jumps round the circle, so its least and greatest values decide
        V = [r - abs(cmath.rect(r, start + math.pi * j / 4) - focus) for j in range(8)]
        count += min(V) <= d + 1e-9 and max(V) >= d - 1e-9
    return count
