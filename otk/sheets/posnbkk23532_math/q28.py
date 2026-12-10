"""ข้อ 28 — x = 1 is always a root, and the other is 2(a − 2)/a = 2 − 4/a, an integer exactly when a | 4: a = 1, 2, 4.

The answer is the tuple of positive a. ``check`` solves each quadratic and tests the roots."""


PARAMS = {'k': 4}
ANSWER = (1, 2, 4)
VARIANTS = [{'k': 6}, {'k': 12}, {'k': 9}]
NOTE = "The parameter k generalises the 4 in 2 − 4/a (the paper's equation is a x² − (3a − 4)x + 2(a − 2) = 0)."


def solve(k=4):
    return tuple(a for a in range(1, k + 1) if k % a == 0)


def check(k=4):
    import math
    out = []
    for a in range(1, 200):
        # a x^2 - (3a - k) x + (2a - k) = 0
        B, C = -(3 * a - k), 2 * a - k
        disc = B * B - 4 * a * C
        if disc < 0 or math.isqrt(disc) ** 2 != disc:
            continue
        r = math.isqrt(disc)
        if (-B + r) % (2 * a) == 0 and (-B - r) % (2 * a) == 0:
            out.append(a)
    return tuple(out)
